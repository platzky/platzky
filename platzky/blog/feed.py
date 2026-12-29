"""What the blog's RSS feed says about each post."""

import mimetypes
from dataclasses import dataclass
from email.utils import format_datetime
from urllib.parse import urlparse

from platzky.models import Post

_DEFAULT_IMAGE_TYPE = "image/jpeg"


@dataclass(frozen=True)
class FeedItem:
    """A post as the feed lists it, with every value ready to be written out.

    Attributes:
        title: Title of the post
        url: Absolute address of the post
        description: Short summary of the post
        published: Publication date in RFC 822 format, empty if the post has none
        cover_url: Absolute URL of the cover image, empty if the post has none
        cover_type: Media type of the cover image
    """

    title: str
    url: str
    description: str
    published: str
    cover_url: str
    cover_type: str


def _image_mime_type(url: str) -> str:
    """Guess the media type of an image from the extension in its URL.

    Args:
        url: Image URL, possibly with a query string

    Returns:
        The media type for the extension, or image/jpeg when it is unknown
    """
    return mimetypes.guess_type(urlparse(url).path)[0] or _DEFAULT_IMAGE_TYPE


def feed_item(post: Post, url: str) -> FeedItem:
    """Describe a post for the feed.

    Args:
        post: Post to describe, with an absolute cover image URL if it has a cover image
        url: Absolute address of the post

    Returns:
        The post's entry in the feed
    """
    return FeedItem(
        title=post.title,
        url=url,
        description=post.excerpt,
        published=format_datetime(post.date) if post.date else "",
        cover_url=post.coverImage.url,
        cover_type=_image_mime_type(post.coverImage.url),
    )
