import logging
import re
from collections.abc import Iterator
from unittest.mock import MagicMock, patch

import pytest
from flask import render_template_string, request
from flask.testing import FlaskClient
from pydantic import ValidationError
from werkzeug.test import TestResponse

from platzky import create_app_from_config
from platzky.config import Config
from platzky.db.site_config_repository import LocalizedContent, SiteConfig
from platzky.engine import Engine
from platzky.platzky import (
    create_app,
    create_engine,
)

_EN = {"name": "English", "flag": "gb", "country": "GB"}
_DE = {"name": "German", "flag": "de", "country": "DE"}
_UK = {"name": "Ukrainian", "flag": "ua", "country": "UA"}


def _config_with_languages(languages: dict[str, dict[str, str]]) -> Config:
    return Config.model_validate(
        {
            "APP_NAME": "test",
            "SECRET_KEY": "secret",  # NOSONAR - hardcoded secret acceptable in tests
            "USE_WWW": False,
            "DEFAULT_LANGUAGE": "en",
            "LANGUAGES": languages,
            "DB": {"TYPE": "json", "DATA": {}},
        }
    )


def _engine_with_languages(languages: dict[str, dict[str, str]]) -> Engine:
    return create_engine(_config_with_languages(languages), _mock_db())


def _mock_db() -> MagicMock:
    """A database mock whose site config is real and empty, as every page render reads it."""
    db = MagicMock()
    db.site_config.get_site_config.return_value = SiteConfig()
    db.site_config.get_localized_content.return_value = LocalizedContent()
    return db


class TestPlatzky:
    @pytest.fixture
    def mock_db(self) -> MagicMock:
        return _mock_db()

    def test_change_language_to_domain_language_redirects_to_its_domain(self):
        """Switching to a language with its own domain redirects to that domain's root."""
        app = _engine_with_languages(
            {"en": {**_EN, "domain": "example.com"}, "de": {**_DE, "domain": "example.de"}}
        )
        response = app.test_client().get("/lang/de")
        assert response.status_code == 302
        assert response.headers.get("Location") == "http://example.de/"

    def test_change_language_to_domainless_language_redirects_to_its_prefix(self):
        """Switching to a language without a domain redirects to its prefix on the main host."""
        app = _engine_with_languages({"en": _EN, "de": _DE})
        response = app.test_client().get("/lang/de")
        assert response.status_code == 302
        assert response.headers.get("Location") == "http://localhost/de/"

    def test_change_language_to_default_language_ignores_the_referrer(self):
        """Switching back to the default language goes to its home, not the referring page."""
        app = _engine_with_languages({"en": _EN, "de": _DE})
        response = app.test_client().get(
            "/lang/en", headers={"Referer": "http://localhost/de/blog/foo"}
        )
        assert response.headers.get("Location") == "http://localhost/"

    def test_change_language_from_a_domain_language_host_goes_to_the_main_domain(self):
        """From another language's domain, a domainless language is reached via the default's."""
        app = _engine_with_languages(
            {
                "en": {**_EN, "domain": "example.com"},
                "de": {**_DE, "domain": "example.de"},
                "uk": _UK,
            }
        )
        response = app.test_client().get("/lang/uk", headers={"Host": "example.de"})
        assert response.headers.get("Location") == "http://example.com/uk/"

    def test_engine_from_create_engine_serves_the_page_at_its_home_page_path(self):
        """An Engine built with its own database shows its home page path at its home."""
        config = Config.model_validate(
            {
                "APP_NAME": "test",
                "SECRET_KEY": "secret",  # NOSONAR - hardcoded secret acceptable in tests
                "USE_WWW": False,
                "DB": {"TYPE": "json", "DATA": {}},
            }
        )
        db = _mock_db()
        db.site_config.get_localized_content.return_value = LocalizedContent(
            home_page_path="/hello"
        )
        app = create_engine(config, db)
        app.add_url_rule("/hello", "hello", lambda: "Hello from the home")

        response = app.test_client().get("/")

        assert response.status_code == 200
        assert response.text == "Hello from the home"

    def test_home_page_path_changed_in_the_database_is_used_on_the_next_request(self):
        config = _config_with_languages({"en": _EN})
        db = _mock_db()
        db.site_config.get_localized_content.return_value = LocalizedContent(
            home_page_path="/first"
        )
        app = create_engine(config, db)
        app.add_url_rule("/first", "first", lambda: "First page")
        app.add_url_rule("/second", "second", lambda: "Second page")
        client = app.test_client()

        before = client.get("/")
        db.site_config.get_localized_content.return_value = LocalizedContent(
            home_page_path="/second"
        )
        after = client.get("/")

        assert (before.text, after.text) == ("First page", "Second page")

    def test_change_language_invalid_locale(self):
        """Test that invalid language codes return 404 and store nothing in the session."""
        app = _engine_with_languages({"en": _EN, "de": _DE})
        with app.test_client() as client:
            response = client.get("/lang/invalid_lang")
            assert response.status_code == 404
            with client.session_transaction() as sess:
                assert "language" not in sess

    def test_templates_url_encode_with_url_link(self):
        app = _engine_with_languages({"en": _EN})
        with app.test_request_context():
            assert render_template_string("{{ url_link('a b/c') }}") == "a%20b%2Fc"

    def test_create_app(self):
        """Test the create_app function."""
        with patch("platzky.platzky.Config.parse_yaml") as mock_parse_yaml:
            with patch("platzky.platzky.create_app_from_config") as mock_create_app_from_config:
                mock_config = MagicMock()
                mock_parse_yaml.return_value = mock_config
                mock_engine = MagicMock()
                mock_create_app_from_config.return_value = mock_engine

                result = create_app("test_config.yml")

                mock_parse_yaml.assert_called_once_with("test_config.yml")
                mock_create_app_from_config.assert_called_once_with(mock_config, development=False)
                assert result == mock_engine

    def test_fake_login_routes(self, mock_db: MagicMock):
        """Test the fake login routes."""
        with patch("platzky.platzky.get_db") as mock_get_db:
            mock_get_db.return_value = mock_db

            config_raw = {
                "USE_WWW": False,
                "APP_NAME": "testing App Name",
                "SECRET_KEY": "secret",
                "SEO_PREFIX": "/seo",
                "TESTING": True,
                "DB": {"TYPE": "json", "DATA": {}},
                "FEATURE_FLAGS": {"FAKE_LOGIN": True},
            }
            config = Config.model_validate(config_raw)

            app = create_app_from_config(config, development=True)
            app.secret_key = "test_secret_key"  # NOSONAR - hardcoded secret acceptable in tests
            client = app.test_client()

            response = client.get("/login")
            html = response.data.decode("utf-8")

            match = re.search(r'name="csrf_token" value="(.+?)"', html)
            csrf_token = match.group(1) if match else None
            assert csrf_token is not None

            # Invalid role returns 401, no session user set
            response = client.post(
                "/login/verify/fake",
                data={"csrf_token": csrf_token, "role": "invalidrole"},
            )
            assert response.status_code == 401
            with client.session_transaction() as sess:
                assert "user" not in sess

            # GET is not allowed
            response = client.get("/login/verify/fake")
            assert response.status_code == 405
            with client.session_transaction() as sess:
                assert "user" not in sess

            response = client.post(
                "/login/verify/fake",
                follow_redirects=True,
                data={"csrf_token": csrf_token, "role": "admin"},
            )
            assert response.status_code == 200
            with client.session_transaction() as sess:
                assert "user" in sess
                assert sess["user"]["username"] == "admin"
                assert sess["user"]["role"] == "admin"

            response = client.post(
                "/login/verify/fake",
                follow_redirects=True,
                data={"csrf_token": csrf_token, "role": "nonadmin"},
            )
            assert response.status_code == 200
            with client.session_transaction() as sess:
                assert "user" in sess
                assert sess["user"]["username"] == "user"
                assert sess["user"]["role"] == "nonadmin"

    def test_fake_login_is_blocked_outside_development(self):
        """Test that fake login is blocked unless the app runs in development mode."""
        config_raw = {
            "USE_WWW": False,
            "APP_NAME": "testing App Name",
            "SECRET_KEY": "secret",
            "SEO_PREFIX": "/seo",
            "DB": {"TYPE": "json", "DATA": {}},
            "FEATURE_FLAGS": {"FAKE_LOGIN": True},
        }

        config = Config.model_validate(config_raw)

        with pytest.raises(
            RuntimeError,
            match="Cannot register FakeLoginPlugin in production",
        ):
            create_app_from_config(config)


class TestLogging:
    @pytest.fixture(autouse=True)
    def root_logger(self) -> Iterator[logging.Logger]:
        """Restore the root logger, which creating an application configures."""
        root_logger = logging.getLogger()
        level, handlers = root_logger.level, root_logger.handlers[:]
        yield root_logger
        root_logger.setLevel(level)
        root_logger.handlers = handlers

    @staticmethod
    def _create_app(development: bool = False, log_level: str | None = None) -> None:
        raw_config = {
            "APP_NAME": "testing App Name",
            "SECRET_KEY": "secret",
            "DB": {"TYPE": "json", "DATA": {}},
        }
        if log_level is not None:
            raw_config["LOG_LEVEL"] = log_level
        config = Config.model_validate(raw_config)
        with patch("platzky.platzky.get_db", return_value=MagicMock()):
            create_app_from_config(config, development=development)

    def test_defaults_to_info(self, root_logger: logging.Logger):
        self._create_app()

        assert root_logger.level == logging.INFO

    def test_development_enables_debug_level(self, root_logger: logging.Logger):
        self._create_app(development=True)

        assert root_logger.level == logging.DEBUG

    def test_log_level_applies_outside_development(self, root_logger: logging.Logger):
        self._create_app(log_level="WARNING")

        assert root_logger.level == logging.WARNING

    def test_log_level_wins_over_development(self, root_logger: logging.Logger):
        self._create_app(development=True, log_level="WARNING")

        assert root_logger.level == logging.WARNING

    def test_log_level_covers_other_libraries(self):
        self._create_app(log_level="DEBUG")

        assert logging.getLogger("some_other_library").getEffectiveLevel() == logging.DEBUG

    @pytest.mark.parametrize(
        "level", ["VERBOSE", "debug", "Debug"], ids=["unknown", "lower", "mixed"]
    )
    def test_invalid_log_level_is_rejected(self, level: str):
        with pytest.raises(ValidationError, match="LOG_LEVEL"):
            self._create_app(log_level=level)

    def test_adds_one_handler_when_none_configured(self, root_logger: logging.Logger):
        root_logger.handlers = []

        self._create_app()
        self._create_app()

        assert len(root_logger.handlers) == 1

    def test_keeps_application_handlers(self, root_logger: logging.Logger):
        app_handler = logging.NullHandler()
        root_logger.handlers = [app_handler]

        self._create_app()

        assert root_logger.handlers == [app_handler]


class TestNoindex:
    @staticmethod
    def _get(noindex: bool, path: str) -> TestResponse:
        config = Config.model_validate(
            {
                "APP_NAME": "testing App Name",
                "SECRET_KEY": "secret",
                "NOINDEX": noindex,
                "DB": {"TYPE": "json", "DATA": {"site_config": {}}},
            }
        )
        app = create_app_from_config(config, development=True)
        return app.test_client().get(path, base_url="http://www.localhost")

    def test_robots_txt_still_allows_crawling_when_on(self):
        # Crawlers must fetch the pages to see their noindex header.
        response = self._get(noindex=True, path="/robots.txt")

        assert response.text == (
            "User-agent: *\nAllow: /\nDisallow: /lang/\nDisallow: /admin/\n\n"
            "Sitemap: https://www.localhost/sitemap.xml"
        )

    @pytest.mark.parametrize(
        ("path", "status"),
        [("/health/liveness", 200), ("/robots.txt", 200), ("/no-such-page", 404)],
    )
    def test_responses_carry_noindex_header_when_on(self, path: str, status: int):
        response = self._get(noindex=True, path=path)

        assert response.status_code == status
        assert response.headers["X-Robots-Tag"] == "noindex"

    @pytest.mark.parametrize(
        ("path", "status"), [("/health/liveness", 200), ("/no-such-page", 404)]
    )
    def test_responses_have_no_robots_header_when_off(self, path: str, status: int):
        response = self._get(noindex=False, path=path)

        assert response.status_code == status
        assert "X-Robots-Tag" not in response.headers


class TestHttpsEnforcement:
    @staticmethod
    def _create_app(development: bool = False) -> Engine:
        config = Config.model_validate(
            {
                "APP_NAME": "testing App Name",
                "SECRET_KEY": "secret",
                "DB": {"TYPE": "json", "DATA": {}},
            }
        )
        with patch("platzky.platzky.get_db", return_value=MagicMock()):
            return create_app_from_config(config, development=development)

    def test_sends_hsts_behind_https_proxy(self):
        client = self._create_app().test_client()

        response = client.get("/health/liveness", headers={"X-Forwarded-Proto": "https"})

        assert response.headers["Strict-Transport-Security"] == "max-age=31536000"

    def test_no_hsts_over_plain_http(self):
        client = self._create_app().test_client()

        response = client.get("/health/liveness")

        assert "Strict-Transport-Security" not in response.headers

    def test_ignores_forwarded_client_address(self):
        app = self._create_app()
        app.add_url_rule("/remote-addr", "remote_addr", lambda: request.remote_addr or "")

        response = app.test_client().get(
            "/remote-addr",
            base_url="http://www.localhost",
            headers={"X-Forwarded-For": "203.0.113.7"},
        )

        assert response.text == "127.0.0.1"

    def test_no_hsts_in_development(self):
        client = self._create_app(development=True).test_client()

        response = client.get("/health/liveness", base_url="https://localhost")

        assert "Strict-Transport-Security" not in response.headers

    @pytest.mark.parametrize("development", [False, True], ids=["production", "development"])
    def test_session_cookie_is_secure_outside_development(self, development: bool):
        app = self._create_app(development=development)

        assert app.config["SESSION_COOKIE_SECURE"] is not development


class TestTrackScript:
    @staticmethod
    def _client() -> FlaskClient:
        config = Config.model_validate(
            {
                "APP_NAME": "testing App Name",
                "SECRET_KEY": "secret",
                "USE_WWW": False,
                "DB": {"TYPE": "json", "DATA": {"site_config": {}}},
            }
        )
        return create_app_from_config(config).test_client()

    def test_page_includes_the_track_script_and_it_is_served(self):
        client = self._client()

        page = client.get("/")
        script = client.get("/static/track.js")

        assert '<script src="/static/track.js" defer></script>' in page.get_data(as_text=True)
        assert script.status_code == 200
