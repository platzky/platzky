# CHANGELOG

<!-- version list -->

## [2.0.0-alpha.24](https://github.com/platzky/platzky/compare/v2.0.0-alpha.23...v2.0.0-alpha.24) (2026-12-29)


### Features

* inherit data-track props from surrounding elements ([#360](https://github.com/platzky/platzky/issues/360)) ([75b6978](https://github.com/platzky/platzky/commit/75b6978c9515f885f4505e95b953dd57cc0e11bc))

## [2.0.0-alpha.23](https://github.com/platzky/platzky/compare/v2.0.0-alpha.22...v2.0.0-alpha.23) (2026-12-29)


### Features

* add provider-neutral analytics event contract ([#358](https://github.com/platzky/platzky/issues/358)) ([6e4d2a4](https://github.com/platzky/platzky/commit/6e4d2a45ae21f84633faa918b4edc972a9483472))


### Bug Fixes

* RSS feed's description, post dates and cover image enclosures ([#350](https://github.com/platzky/platzky/issues/350)) ([5848b70](https://github.com/platzky/platzky/commit/5848b70f0053cb8fb4bfb7891725b07a6a856021))

## [2.0.0-alpha.22](https://github.com/platzky/platzky/compare/v2.0.0-alpha.21...v2.0.0-alpha.22) (2026-12-02)


### ⚠ BREAKING CHANGES

* plugins may build their shortcodes

### Features

* plugins may build their shortcodes ([2556637](https://github.com/platzky/platzky/commit/2556637e7edb6b34af0d3a56dfdb9686d25e2b6b))

## [2.0.0-alpha.21](https://github.com/platzky/platzky/compare/v2.0.0-alpha.20...v2.0.0-alpha.21) (2026-11-16)


### Bug Fixes

* **seo:** NOINDEX only sends the header; robots.txt lets crawlers see it ([#349](https://github.com/platzky/platzky/issues/349)) ([49cca97](https://github.com/platzky/platzky/commit/49cca97c59778df43167667369c505f41c7829b5))

## [2.0.0-alpha.20](https://github.com/platzky/platzky/compare/v2.0.0-alpha.19...v2.0.0-alpha.20) (2026-11-16)


### ⚠ BREAKING CHANGES

* **blog:** serve posts and pages only under their own language ([#347](https://github.com/platzky/platzky/issues/347))
* **site-config:** one per-language format for site content ([#338](https://github.com/platzky/platzky/issues/338))
* **db:** expose document and database for host-app repositories ([#334](https://github.com/platzky/platzky/issues/334))
* **db:** GraphQL site config and plugin config repositories ([#330](https://github.com/platzky/platzky/issues/330))
* **db:** replace branding getters with get_site_settings ([#329](https://github.com/platzky/platzky/issues/329))

### Features

* **db:** expose document and database for host-app repositories ([#334](https://github.com/platzky/platzky/issues/334)) ([0c0d581](https://github.com/platzky/platzky/commit/0c0d581c9d990bf97688117d7b5b4f44d34737c9))
* **db:** GraphQL site config and plugin config repositories ([#330](https://github.com/platzky/platzky/issues/330)) ([019cff5](https://github.com/platzky/platzky/commit/019cff599c988054f46aab79596fd7d8ca94c79c))
* **db:** JSON and GraphQL blog repositories ([#333](https://github.com/platzky/platzky/issues/333)) ([672d973](https://github.com/platzky/platzky/commit/672d973ee6c27544734347216c564224c94d76df))
* **db:** Mongo site config and plugin config repositories ([#332](https://github.com/platzky/platzky/issues/332)) ([7636cd9](https://github.com/platzky/platzky/commit/7636cd9ea36f4f9d8607324ddbc5b0aca46be4f2))
* **db:** replace branding getters with get_site_settings ([#329](https://github.com/platzky/platzky/issues/329)) ([e99013a](https://github.com/platzky/platzky/commit/e99013a0bd5b67c8e2aa69e72c93021863ddae90))
* **db:** site config and plugin config repositories ([#327](https://github.com/platzky/platzky/issues/327)) ([3a7fad2](https://github.com/platzky/platzky/commit/3a7fad20987cb9e2dd86e3eaa7bc50ae050e8212))
* **home:** home page reloves per request ([#345](https://github.com/platzky/platzky/issues/345)) ([c75a6aa](https://github.com/platzky/platzky/commit/c75a6aad2ff47c85f74743224ee7e3789d33db92))
* introduced hsts ([#312](https://github.com/platzky/platzky/issues/312)) ([4baa63f](https://github.com/platzky/platzky/commit/4baa63fef0d5e8a9138c704a020f83d44f4c62ab))
* **seo:** canonical, sitemap and hreflang for the per-language home page ([#346](https://github.com/platzky/platzky/issues/346)) ([ca99c47](https://github.com/platzky/platzky/commit/ca99c47cf7fb648df4e4dc0894e620d6dce3463f))
* **site-config:** one per-language format for site content ([#338](https://github.com/platzky/platzky/issues/338)) ([657faec](https://github.com/platzky/platzky/commit/657faecef96649384e89d78806c1e595a051efc9))


### Bug Fixes

* **blog:** serve posts and pages only under their own language ([#347](https://github.com/platzky/platzky/issues/347)) ([d83c877](https://github.com/platzky/platzky/commit/d83c8773a51e254234a78ed467eed2072d8d0480))
* **db:** align GraphQL blog repository with BlogRepository ([#335](https://github.com/platzky/platzky/issues/335)) ([aab7b31](https://github.com/platzky/platzky/commit/aab7b3110bd58d7478a6651ba4d11993ebcbc6ed))
* **seo:** excluded sitemap prefixes apply in every language ([#344](https://github.com/platzky/platzky/issues/344)) ([9cdd8ed](https://github.com/platzky/platzky/commit/9cdd8eda401b7bffa1b4aa5cded508048a32f948))

## [2.0.0-alpha.19](https://github.com/platzky/platzky/compare/v2.0.0-alpha.18...v2.0.0-alpha.19) (2026-10-21)


### Bug Fixes

* secure images ([#322](https://github.com/platzky/platzky/issues/322)) ([4a33d7c](https://github.com/platzky/platzky/commit/4a33d7c9685daa6241c9e6ad131663f60c523865))

## [2.0.0-alpha.18](https://github.com/platzky/platzky/compare/v2.0.0-alpha.17...v2.0.0-alpha.18) (2026-10-20)


### Features

* multilang responses from api introduced ([#320](https://github.com/platzky/platzky/issues/320)) ([c39b3cc](https://github.com/platzky/platzky/commit/c39b3ccd0d5fd2d306e5c2c5586e8d9f484e1e0c))

## [2.0.0-alpha.17](https://github.com/platzky/platzky/compare/v2.0.0-alpha.16...v2.0.0-alpha.17) (2026-10-19)


### Features

* show a content error page when a post cannot be rendered ([#314](https://github.com/platzky/platzky/issues/314)) ([6681464](https://github.com/platzky/platzky/commit/6681464d25a3dfc0ae2ae4ef2d05edc4eebdf203))


### Bug Fixes

* render Markdown in posts, pages and the footer ([#316](https://github.com/platzky/platzky/issues/316)) ([0993c19](https://github.com/platzky/platzky/commit/0993c1913b16eacd10181cdf19cda6e197d0ef55))

## [2.0.0-alpha.16](https://github.com/platzky/platzky/compare/v2.0.0-alpha.15...v2.0.0-alpha.16) (2026-09-27)


### Features

* cli introduced ([#307](https://github.com/platzky/platzky/issues/307)) ([34bd487](https://github.com/platzky/platzky/commit/34bd487ba5c2da3b7fce23645c657745b782d7ec))
* each language has its own routing ([#298](https://github.com/platzky/platzky/issues/298)) ([7a67bb9](https://github.com/platzky/platzky/commit/7a67bb942ceb9fc3a4272fd18f5476365744c4fd))

## [2.0.0-alpha.15](https://github.com/platzky/platzky/compare/v2.0.0-alpha.14...v2.0.0-alpha.15) (2026-09-21)


### Features

* footer added ([#299](https://github.com/platzky/platzky/issues/299)) ([e327bfe](https://github.com/platzky/platzky/commit/e327bfe8373c04b91dbbd9b15d8520ae3a2ba293))
* slideshow shortcode added ([#296](https://github.com/platzky/platzky/issues/296)) ([6aa9a7b](https://github.com/platzky/platzky/commit/6aa9a7ba849d41569412a8b7c4c85ae4ea30d221))


### Bug Fixes

* stricter endpoint check ([#302](https://github.com/platzky/platzky/issues/302)) ([9bc16d6](https://github.com/platzky/platzky/commit/9bc16d6b5e88f5f8cebe83c4b47f0c882b7f1a9b))

## [2.0.0-alpha.14](https://github.com/platzky/platzky/compare/v2.0.0-alpha.13...v2.0.0-alpha.14) (2026-09-03)


### Bug Fixes

* Improved URL validations ([cb4a7d8](https://github.com/platzky/platzky/commit/cb4a7d813d075732a3b9a4e4b84fa17f7fb96997))

## [2.0.0-alpha.13](https://github.com/platzky/platzky/compare/v2.0.0-alpha.12...v2.0.0-alpha.13) (2026-09-03)


### ⚠ BREAKING CHANGES

* support for custom content types ([#291](https://github.com/platzky/platzky/issues/291))

### Features

* support for custom content types ([#291](https://github.com/platzky/platzky/issues/291)) ([2106fe4](https://github.com/platzky/platzky/commit/2106fe4752e1d6f93726951c9ae50d84286055b5))

## [2.0.0-alpha.12](https://github.com/platzky/platzky/compare/v2.0.0-alpha.11...v2.0.0-alpha.12) (2026-08-03)


### Features

* add #overlay-root portal target to enable showing elements above whole app ([#290](https://github.com/platzky/platzky/issues/290)) ([9cc12d0](https://github.com/platzky/platzky/commit/9cc12d01fe826a754f03c293f52e2154db15183a))
* introduced storage transports ([#282](https://github.com/platzky/platzky/issues/282)) ([578d9d1](https://github.com/platzky/platzky/commit/578d9d183f6d8b871e870d018199939f6f233486))

## [2.0.0-alpha.11](https://github.com/platzky/platzky/compare/v2.0.0-alpha.10...v2.0.0-alpha.11) (2026-07-07)


### Bug Fixes

* corrected path for locale ([#264](https://github.com/platzky/platzky/issues/264)) ([6ad23c4](https://github.com/platzky/platzky/commit/6ad23c4211469b09608d940ab9e77922422c338d))

## [2.0.0-alpha.10](https://github.com/platzky/platzky/compare/v2.0.0-alpha.9...v2.0.0-alpha.10) (2026-07-05)


### Bug Fixes

* more accurate exceptions on nonexisting content ([#261](https://github.com/platzky/platzky/issues/261)) ([7d15ba3](https://github.com/platzky/platzky/commit/7d15ba37fbd54f653a82f4b2bb3dacfc4b76a6dc))

## [2.0.0-alpha.9](https://github.com/platzky/platzky/compare/v2.0.0-alpha.8...v2.0.0-alpha.9) (2026-07-03)


### Features

* apps can add their own capabilities ([#259](https://github.com/platzky/platzky/issues/259)) ([18ad645](https://github.com/platzky/platzky/commit/18ad6453cd886e6254c4fbd20c7ce6febf9fc16e))

## [2.0.0-alpha.8](https://github.com/platzky/platzky/compare/v2.0.0-alpha.7...v2.0.0-alpha.8) (2026-06-23)


### Features

* add custom CSS support and hero shortcode ([#253](https://github.com/platzky/platzky/issues/253)) ([9e13f81](https://github.com/platzky/platzky/commit/9e13f81cffdc1e29c7f7850e99928f67052aba18))

## [2.0.0-alpha.7](https://github.com/platzky/platzky/compare/v2.0.0-alpha.6...v2.0.0-alpha.7) (2026-06-18)


### Bug Fixes

* coverImage in graphql is now optional ([#250](https://github.com/platzky/platzky/issues/250)) ([574c29d](https://github.com/platzky/platzky/commit/574c29d7ddc7fcfa034b2d0fbe72d8e614261a97))

## [2.0.0-alpha.6](https://github.com/platzky/platzky/compare/v2.0.0-alpha.5...v2.0.0-alpha.6) (2026-06-18)


### Features

* add configurable homepage path with blog prefix validation ([#248](https://github.com/platzky/platzky/issues/248)) ([05dc786](https://github.com/platzky/platzky/commit/05dc786206b1fa8e0a6143fc131283747e5c76e9))

## [2.0.0-alpha.5](https://github.com/platzky/platzky/compare/v2.0.0-alpha.4...v2.0.0-alpha.5) (2026-06-18)


### Bug Fixes

* language handling of menu items in graphql is working now ([#246](https://github.com/platzky/platzky/issues/246)) ([6768c06](https://github.com/platzky/platzky/commit/6768c06e18eff6bd88711cc161e7210cb4d85d49))

## [2.0.0-alpha.4](https://github.com/platzky/platzky/compare/v2.0.0-alpha.3...v2.0.0-alpha.4) (2026-06-17)


### Features

* add HTML injector plugin base for page head/body injection ([#244](https://github.com/platzky/platzky/issues/244)) ([ad1de48](https://github.com/platzky/platzky/commit/ad1de48782407f0168ec7eda78a25b0f2daba4d4))

## [2.0.0-alpha.3](https://github.com/platzky/platzky/compare/v2.0.0-alpha.2...v2.0.0-alpha.3) (2026-06-13)


### Features

* added field as contenttype ([#240](https://github.com/platzky/platzky/issues/240)) ([45fb65c](https://github.com/platzky/platzky/commit/45fb65c5acaf8c34c03ed161900a192866210c07))


### Bug Fixes

* Add sitemap filtering and improve SEO meta tag ([#241](https://github.com/platzky/platzky/issues/241)) ([be5ce91](https://github.com/platzky/platzky/commit/be5ce917dcc1f45d04eac7db18cfab5c63540397))

## [2.0.0-alpha.2](https://github.com/platzky/platzky/compare/v2.0.0-alpha.1...v2.0.0-alpha.2) (2026-06-07)


### Bug Fixes

* transforming fields method added ([#236](https://github.com/platzky/platzky/issues/236)) ([514bd92](https://github.com/platzky/platzky/commit/514bd92b6c0046c9266d44b0d866b51d5f86bd45))

## [2.0.0-alpha.1](https://github.com/platzky/platzky/compare/v2.0.0-alpha...v2.0.0-alpha.1) (2026-06-06)


### Features

* add login plugins ([#227](https://github.com/platzky/platzky/issues/227)) ([a4fec9f](https://github.com/platzky/platzky/commit/a4fec9fe4f5f916b53f209c9c47d79f0d578df2c))

## [2.0.0-alpha](https://github.com/platzky/platzky/compare/v1.5.1...v2.0.0-alpha) (2026-05-12)


### ⚠ BREAKING CHANGES

* drop deprecated functionality ([#215](https://github.com/platzky/platzky/issues/215))

### Code Refactoring

* drop deprecated functionality ([#215](https://github.com/platzky/platzky/issues/215)) ([6a8ddbc](https://github.com/platzky/platzky/commit/6a8ddbc51f1c1f2277c205fde514b96475b3140c))

## [1.5.1](https://github.com/platzky/platzky/compare/v1.5.0...v1.5.1) (2026-05-12)


### Bug Fixes

* release no more uses cache ([#204](https://github.com/platzky/platzky/issues/204)) ([cdc8f78](https://github.com/platzky/platzky/commit/cdc8f78261e41c62502532143c5275be8a8d0df3))

## [1.5.0](https://github.com/platzky/platzky/compare/1.4.11...v1.5.0) (2026-05-11)


### Features

* added shortcodes, plugin repository and capability plugin bases ([#198](https://github.com/platzky/platzky/issues/198)) ([4e8bb19](https://github.com/platzky/platzky/commit/4e8bb19825a60e54eccb08c15cd5cd427068880c))

## v1.4.11 (2026-05-05)

### Bug Fixes

- Updated dependencies failing audit ([#197](https://github.com/platzky/platzky/pull/197),
  [`8657864`](https://github.com/platzky/platzky/commit/8657864fcdfd4c755b881043a7cd490431a77286))

### Chores

- More security checks introduced ([#192](https://github.com/platzky/platzky/pull/192),
  [`a5f5acb`](https://github.com/platzky/platzky/commit/a5f5acb9602b427b238731066bba610ea089da05))

- **ci**: Bump actions/download-artifact from 7 to 8
  ([#189](https://github.com/platzky/platzky/pull/189),
  [`4b0eefb`](https://github.com/platzky/platzky/commit/4b0eefbbd6740f62e9f348574393b4aa43b6c5bf))

- **ci**: Bump actions/upload-artifact from 6 to 7
  ([#190](https://github.com/platzky/platzky/pull/190),
  [`d7441ec`](https://github.com/platzky/platzky/commit/d7441ec05b700446fd5fd51d4c532c42637fca7c))


## v1.4.10 (2026-02-12)

### Bug Fixes

- Sonarqube .get fix ([#188](https://github.com/platzky/platzky/pull/188),
  [`cfdecb8`](https://github.com/platzky/platzky/commit/cfdecb8a37610fb0f1c0652a15da943e7fcd5633))


## v1.4.9 (2026-02-12)

### Bug Fixes

- Sonarqube error fixed ([#187](https://github.com/platzky/platzky/pull/187),
  [`a2e273d`](https://github.com/platzky/platzky/commit/a2e273d617d429d5fdfbdf3f204dbd174d542ae2))


## v1.4.8 (2026-02-12)

### Bug Fixes

- Main sonarqube issues fixed ([#186](https://github.com/platzky/platzky/pull/186),
  [`c25acd2`](https://github.com/platzky/platzky/commit/c25acd2977967482b979232e382c40dcd20ffce9))

### Chores

- **deps)(deps-dev**: Bump pytest from 8.4.2 to 9.0.2
  ([#181](https://github.com/platzky/platzky/pull/181),
  [`55c6987`](https://github.com/platzky/platzky/commit/55c698787be9200aab60a2c3129fdee56bcac324))


## v1.4.7 (2026-02-12)

### Bug Fixes

- Support Python 3.14 by bumping Flask-Minify to ^0.50
  ([#184](https://github.com/platzky/platzky/pull/184),
  [`94a3d34`](https://github.com/platzky/platzky/commit/94a3d3465db4c5705ecb83178d986ef3edebe573))

### Chores

- Added docs for cookiecuttero ([#183](https://github.com/platzky/platzky/pull/183),
  [`d4137af`](https://github.com/platzky/platzky/commit/d4137afecf6c640026f715ec648f6925c382b712))


## v1.4.6 (2026-02-11)

### Bug Fixes

- Add security audit step and update GitHub Actions workflows
  ([#176](https://github.com/platzky/platzky/pull/176),
  [`b39aa25`](https://github.com/platzky/platzky/commit/b39aa258055ebc45144727ce0b5849800b03d5e4))


## v1.4.5 (2026-02-10)

### Bug Fixes

- Migrated to new way of inserting Changelog ([#175](https://github.com/platzky/platzky/pull/175),
  [`79e4574`](https://github.com/platzky/platzky/commit/79e457470903d7f6d7ce39bf5564f2925e17b04d))


## v1.4.3 (2026-02-10)

- fix: fix semantic-release config and add comprehensive plugin documentation (#173)


## v1.4.2 (2026-02-03)

- fix: simplify feature flags (#172)


## v1.4.1 (2026-02-01)

- fix: lower privileges for pipeline (#171)


## v1.4.0 (2026-02-01)

- feat: implement feature flags system with config refactor (#169)


## v1.3.1 (2026-01-29)

- fix: can use domains which are not specified in config (#170)


## v1.3.0 (2026-01-23)

- feat: added attachments support in notifiers (#164)


## v1.2.2 (2026-01-18)

- fix: styling fixes for left panel (#158)


## v1.2.1 (2026-01-15)

- fix: page allows back lack of language - it has default (#157)


## v1.2.0 (2026-01-12)

- feat: better returns and linting (#156)


## v1.1.0 (2026-01-05)

- feat: add plugin translation support with security and stability fixes (#135)


## v1.0.1 (2025-10-16)

- fix: Add OpenTelemetry logging instrumentation for trace context propagation (#127)


## v1.0.0 (2025-10-13)

- feat: introduce telemetry support (#120)
- docs: add documentation (#118)


## v0.4.3 (2025-10-02)

### Bug Fixes

- Upload to repository added ([#105](https://github.com/platzky/platzky/pull/105),
  [`43c4c7c`](https://github.com/platzky/platzky/commit/43c4c7c14997aef8fe7c45761706e4a3c8821f26))


## v0.4.2 (2025-10-02)

### Bug Fixes

- Fix semantic release ([#104](https://github.com/platzky/platzky/pull/104),
  [`ef9326d`](https://github.com/platzky/platzky/commit/ef9326d9d3303c45c51e2d64d18af28c479cb77d))


## v0.4.1 (2025-09-30)

### Bug Fixes

- Fixed publishing in pipeline ([#101](https://github.com/platzky/platzky/pull/101),
  [`9adce07`](https://github.com/platzky/platzky/commit/9adce079fe056c2f93678991e2fba8a141c787e3))


## v0.4.0 (2025-09-30)

### Bug Fixes

- Clean up naming ([#96](https://github.com/platzky/platzky/pull/96),
  [`c649f87`](https://github.com/platzky/platzky/commit/c649f87a403095405a1a83e5d6506716858fe973))

- Fix semantic release ([#99](https://github.com/platzky/platzky/pull/99),
  [`ae9a76c`](https://github.com/platzky/platzky/commit/ae9a76c54e815780cb71865ba73ef8e68c2d6a9a))

- Release test fix ([#100](https://github.com/platzky/platzky/pull/100),
  [`7a93082`](https://github.com/platzky/platzky/commit/7a93082b28f28296e7ae91e5b7b5aa8b5cc3d450))

### Chores

- Added semantic-release version to pipeline ([#97](https://github.com/platzky/platzky/pull/97),
  [`6606434`](https://github.com/platzky/platzky/commit/6606434d89b6901bcdc672a95fb95f74f7e87d1f))

- Changelog fix ([#98](https://github.com/platzky/platzky/pull/98),
  [`22339f8`](https://github.com/platzky/platzky/commit/22339f8c014e4e4f79a7be20c6dce19e3db4aeb6))

- Fix semantic release ([#94](https://github.com/platzky/platzky/pull/94),
  [`a27df36`](https://github.com/platzky/platzky/commit/a27df3637bc24bff0fcc7001e8a7a2b34d94f8b2))

* chore: fix semantic release

* fix pipeline

- Fix semantic release ([#95](https://github.com/platzky/platzky/pull/95),
  [`83c349a`](https://github.com/platzky/platzky/commit/83c349a65125ea8c92b8f0b08505135d9941c85f))

* chore: fix semantic release

* removed pypi token

### Features

- Introducing mongodb as one of db ([#93](https://github.com/platzky/platzky/pull/93),
  [`f6ad94a`](https://github.com/platzky/platzky/commit/f6ad94a0e316e4dce99cf5e8d31904f3d667fee8))


## v0.3.6 (2025-06-05)

- fix: fixed issue with not displaying plugins in the admin panel


## v0.3.5 (2025-06-01)

- fix: fake login and whole engine now uses csrf


## v0.3.4 (2025-06-01)


## v0.3.3 (2025-05-26)

- feat: added support for using github as database


## v0.3.2 (2025-05-18)

- feat: Fake login functionality introduced


## v0.3.1 (2025-03-16)

- feat: Added a new plugin loading mechanism to manage and process plugins effectively.


## v0.3.0 (2025-02-19)

- removed deprecated plugins import (now they are only loaded if they are installed)


## v0.2.18 (2025-02-06)

- fix: UTF emails working


## v0.2.17 (2025-02-05)

- fix: fixed dynamic css


## v0.2.16 (2025-02-05)

- feature: added app_description for applications


## v0.2.15 (2025-02-02)

- fix: plugins loading


## v0.2.14 (2025-02-02)

- fix: plugins loading


## v0.2.13 (2024-11-30)

- feat: added handling multiple languages in menu


## v0.2.12 (2024-11-20)

- feat: added feature flags


## v0.2.11 (2024-10-29)

- feat: add alt text for language icons
- fix: insufficient sidebar responsiveness
- feat: add alt text for link in logo


## v0.2.10 (2024-10-13)

### Bug Fixes

- Adds some zIndex to ensure that left panel is always on top
  ([#12](https://github.com/platzky/platzky/pull/12),
  [`99dc24f`](https://github.com/platzky/platzky/commit/99dc24f50745b299a00de5fd1ddcf152b584049f))

- Broken iframe attr ([#11](https://github.com/platzky/platzky/pull/11),
  [`20087da`](https://github.com/platzky/platzky/commit/20087dab2aeb454cc3e832c6e851ae84daddf410))

### Features

- Add proper html lang ([#9](https://github.com/platzky/platzky/pull/9),
  [`da5ecfc`](https://github.com/platzky/platzky/commit/da5ecfc763977b74979eed459bf812070e4c97b2))

closes Problematy/goodmap#90

- Change color of language change selection ([#5](https://github.com/platzky/platzky/pull/5),
  [`005b142`](https://github.com/platzky/platzky/commit/005b142dcee62414a43bea30a67a5712bec7a55e))

closes Problematy/goodmap#131

- Change size of title bar in the subpages ([#6](https://github.com/platzky/platzky/pull/6),
  [`60dffe9`](https://github.com/platzky/platzky/commit/60dffe918e63b3926b6a1740cd970e0e8afe390e))

Closes #132

- Reduce top bar height ([#8](https://github.com/platzky/platzky/pull/8),
  [`0f8aa87`](https://github.com/platzky/platzky/commit/0f8aa87addefc10edf838716641afec5a535d47a))

closes Problematy/goodmap#125


## v0.2.9 (2024-09-27)

- fix: sitemap gives proper links for blog posts


## v0.2.8 (2024-09-26)

### Bug Fixes

- Sitemap no longer crashes ([#40](https://github.com/platzky/platzky/pull/40),
  [`90fc436`](https://github.com/platzky/platzky/commit/90fc436018c570fff65acb6e2afb3199ed639bed))


## v0.2.7 (2024-09-26)

- fix: add alt text for logo
- fix: removed leaflet dependency


## v0.2.6 (2024-08-24)

- feature: add support for favicons


## v0.2.5 (2024-07-25)

- fix: plugin loader now loads plugins when db is set to graphql


## v0.2.4 (2024-07-23)

- fix: set default page title as app name
- fix: added missing google tag manager plugin
- fix: fixed hreflang and html lang


## v0.2.3 (2024-07-17)

- fix: added necessary interface for platzky


## v0.2.2 (2024-05-30)

- fix: fixed standardization of comments in gql db


## v0.2.1 (2024-05-28)

- fix: moved pydantic to requirements
- fix: removed questions from core logic


## v0.2.0 (2024-05-27)

- made config file stricter
- created DB dynamic loading
- introduced models for webpage
- improved better plugin loader
