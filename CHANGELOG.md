## [0.16.2] - 2026-12-22

### 🐛 Bug Fixes

- *(assets-web)* Authenticate to the edit-session Redis in the reclaim job

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.16.1
## [0.16.1] - 2026-12-13

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.16.0
- Grant id-token to release and deploy workflow callers
- Call the shared lockfile update workflow
- Drop the pull_request trigger from tag-release
## [0.16.0] - 2026-12-02

### 🚀 Features

- *(reclaim)* Accept hashed pending asset ids from catalog-api

### 🐛 Bug Fixes

- *(ci)* Look up the lockfile update branch without a 404 body

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.15.4
- Open lockfile updates as pull requests
## [0.15.4] - 2026-12-01

### 🐛 Bug Fixes

- *(deps)* Require sweetrpg-web-core 0.2.2
- *(cache)* Use the RedisCache backend name

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.15.3
- Commit lockfile updates as sweetrpg-ci through the GitHub API
- Update dependencies (uv lock --upgrade)
## [0.15.3] - 2026-11-28

### 🐛 Bug Fixes

- Validate the pending-list response before reclaiming staged files

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.15.2
## [0.15.2] - 2026-11-27

### 🐛 Bug Fixes

- Add per-user limits for pending uploads
- Keep asset file writes in one place
- Make the storage path check visible to static analysis

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.15.1
## [0.15.1] - 2026-11-27

### 🐛 Bug Fixes

- Tighten asset write permissions and request logging
- Constrain asset storage paths

### 📚 Documentation

- Add the feature work checkpoint pointer

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.15.0
## [0.15.0] - 2026-11-04

### 🚀 Features

- *(kubernetes)* Enable OpenFeature in deployment annotations
- *(footer)* Use the standard three-line site footer

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.14.4
- Bump Python version to 3.14.7
- Update to standard labels
## [0.14.4] - 2026-08-25

### 🐛 Bug Fixes

- *(deps)* Move PyJWT to runtime dependencies

### 💼 Other

- Update development status to beta in pyproject.toml

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.14.3
## [0.14.3] - 2026-08-24

### 🐛 Bug Fixes

- *(docker)* Regenerate lockfile with uwsgi and fail builds on stale locks

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.14.1
## [0.14.2] - 2026-08-24

### 🐛 Bug Fixes

- Add missing dependency

### ⚙️ Miscellaneous Tasks

- *(debug)* Switch to manual workflow trigger
- *(release)* Merge master into develop after v0.14.1
## [0.14.1] - 2026-08-24

### 🐛 Bug Fixes

- Release workflow


## [0.14.0] - 2026-08-24

### 🚀 Features

- *(dev)* Add SHARED_URL to dev configmap
- *(i18n)* Extract user-facing strings into Flask-Babel catalogs
- *(assets)* Derive file extension from content type
- *(maintenance)* Redirect to shared-web maintenance page instead of rendering 503 in-place

### 🐛 Bug Fixes

- *(ci)* Generate coverage data for the report steps
- Add logging
- Proper logging level

### 💼 Other

- *(deps)* Migrate to uv for dependency management and task running
- Resolve conflicts with develop (i18n); port flask-babel dep to pyproject

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.13.1
## [0.13.1] - 2026-08-22

### 🐛 Bug Fixes

- *(deps)* Regenerate requirement lock files for pyjwt

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.13.0
## [0.13.0] - 2026-08-22

### 🚀 Features

- *(assets)* Pass shared_url to main template

### 🐛 Bug Fixes

- *(kubernetes)* Add verbose flag to reclaim cronjob curl command
- *(auth)* Accept forwarded user bearer tokens on asset writes

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.12.5
## [0.12.5] - 2026-08-21

### 🐛 Bug Fixes

- *(kubernetes)* Wire up the shared-session Redis auth secret
- *(templates)* Use shared URL for static CSS assets

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.12.4
- Merge master into develop after hotfix/shared-session-redis-auth
## [0.12.4] - 2026-08-21

### 🐛 Bug Fixes

- *(reclaim-job)* Use variable expansion, not command substitution, for token header
- *(config)* Point REDIS_HOST vars at cache Service, not stale redis name
- *(kubernetes)* Fix cpu resource limit quantity that never matched ArgoCD's applied manifest
- *(tracing)* Use bare "assets-web" for the OTel service.name

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.12.3
## [0.12.3] - 2026-08-19

### 🐛 Bug Fixes

- *(reclaim)* Match staged asset ids back to their session's raw sub

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.12.2
## [0.12.2] - 2026-08-19

### 🐛 Bug Fixes

- *(auth)* Read shared session cookie directly instead of nonexistent ForwardAuth headers

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.12.1
- Merge master into develop after shared-session-auth hotfix
## [0.12.1] - 2026-08-18

### 🐛 Bug Fixes

- *(assets)* Use os.path.splitext for filename extension
- *(assets)* Correct asset store/delete path resolution, add staged-asset reclaim job
- *(web)* Repoint / and maintenance page logo/favicon at shared-web

### 💼 Other

- Catch up with develop

### ⚙️ Miscellaneous Tasks

- Merge master into develop after v0.12.0
## [0.12.0] - 2026-08-16

### 🚀 Features

- Search for matching type for an asset
- *(assets)* Add logging and fix asset storage paths

### 🐛 Bug Fixes

- Use f-string

### 💼 Other

- *(blueprints)* Remove debug header comments from _populate

### 🚜 Refactor

- *(web)* Rename SWEETRPG_ROOT_URL to ROOT_URL and reorganize static assets
- *(blueprints)* Replace print statements with proper logging

### 🧪 Testing

- Remove obsolete test files

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.11.1
- Rename license file
- Disable some tests temporarily
## [0.11.1] - 2026-08-14

### 🐛 Bug Fixes

- Use a bare port number in errors-shared-web Middleware

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.11.0
## [0.11.0] - 2026-08-14

### 🚀 Features

- Route generic error status codes to shared-web

### 🐛 Bug Fixes

- *(kubernetes)* Remove stale podmonitor.yaml kustomize reference
- Update errors-shared-web Middleware for shared-web's renamed Service

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.10.0
## [0.10.0] - 2026-08-13

### 🚀 Features

- *(static)* Add edit/accept/cancel UI icons
- *(static)* Add inline-edit field and icon-button CSS
- *(assets)* Add cover-staged/sample-staged kinds and DELETE endpoint
- *(assets)* Add sample to ALLOWED_KINDS

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.9.0
- Add reloader annotation, pod monitor
## [0.9.0] - 2026-08-11

### 🚀 Features

- Add Broadsheet CSS and footer fade JS
- *(assets)* Enforce upload size and content-type limits

### 🐛 Bug Fixes

- *(tests)* Update stale logo path assertion in test_web.py
## [0.8.1] - 2026-08-11

### 🐛 Bug Fixes

- Separate assets favicon from the rest
- *(css)* Add theme-aware --color-surface token for .card background

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.8.0
- Create separate folders for app image assets
- Move assets logo into its own folder
- Create other asset folders
## [0.8.0] - 2026-08-10

### 🚀 Features

- *(templates)* Simplify main page info box text

### 🐛 Bug Fixes

- *(web)* Truncate build hash to 8 chars in footer

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.7.0
- Update favicon
## [0.7.0] - 2026-08-09

### 🚀 Features

- *(assets)* Add a cover asset kind and cover-image CSS for catalog-web
- *(avatar-menu)* Always-present menu shared assets - mystery-man icon, promote theme.js
- *(web)* Move hardcoded HTML to Jinja templates, organize static assets by type, add ROOT_URL

### 🐛 Bug Fixes

- *(ci)* Scope Docker Build's concurrency group by ref
- *(kubernetes)* Make ArgoCD's per-release image tag override actually apply
- *(web)* Wire APPLICATION_BASE_PATH into the WSGI environ so url_for() actually prefixes URLs

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.6.4
## [0.6.4] - 2026-08-08

### 🐛 Bug Fixes

- Load build info from build-info.json and set SCRIPT_NAME for url_for path generation

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.6.3
## [0.6.3] - 2026-08-08

### 🐛 Bug Fixes

- Move stray files to correct subdirectories
- Add comment headers to CSS files and revert test assertion
- Include template files in package manifest
- Correct template_folder path for blueprint

### 🚜 Refactor

- *(web)* Move hardcoded HTML templates to Jinja2 template files
- *(static)* Extract CSS to files and organize static assets by type

### 🧪 Testing

- Update static file paths to match new directory structure

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.6.2
## [0.6.2] - 2026-08-08

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.6.1
## [0.6.1] - 2026-08-08

### 🐛 Bug Fixes

- *(web)* Use url_for for static asset paths to support path prefixes

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.6.0
## [0.6.0] - 2026-08-08

### 🚀 Features

- *(avatar-menu)* Always-present menu shared assets - mystery-man icon, promote theme.js
- *(web)* Blueprint logo and dynamic platform link on front page
- *(assets)* Add a cover asset kind and cover-image CSS for catalog-web

### 🐛 Bug Fixes

- *(ci)* Scope Docker Build's concurrency group by ref
- *(kubernetes)* Make ArgoCD's per-release image tag override actually apply

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.5.0
## [0.5.0] - 2026-08-08

### 🚀 Features

- *(avatar-menu)* Support a Gravatar image with letter-avatar fallback

### 🐛 Bug Fixes

- *(ci)* Correct sweetrpg/kubernetes manifest path for update-deployment

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.4.1
## [0.4.1] - 2026-08-05

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.4.0
## [0.4.0] - 2026-08-05

### 🚀 Features

- *(assets-web)* Wire up AdminClient for admin-api integration
- *(assets-web)* Render a maintenance page during active maintenance mode
- *(static)* Add shared avatar-menu CSS/JS
- *(styles)* Add dark-theme variables and centralize shared component CSS
- *(branding)* Serve SVG logo variants for nav swap

### 🐛 Bug Fixes

- *(kubernetes)* Rename resources to namespace-scoped web-v1 convention

### 💼 Other

- Add admin-api-client.py git dependency

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop after v0.3.0
- Start work on #18 (suite-avatar-menu)
- Add SVG versions of site logo
## [0.3.0] - 2026-08-02

### 🚀 Features

- *(tooling)* Move to Python 3.14 and uv (#233)
- Add new images
- *(ci)* Add pytest-cov step summary, artifact upload (#249)
- *(ci)* Add warn-only coverage threshold check (79%) (#251)
- *(ci)* Add coverage badge, fix pre-existing broken badge link (#252)
- *(assets-web)* Style placeholder page with SweetRPG branding

### 🐛 Bug Fixes

- *(ci)* Docs job's uv install fails against a uv-managed Python (#234)
- *(ci)* Don't create a second venv on top of setup-uv's own (#235)
- *(ci)* Validate PRs into master too, not just develop (#238)
- Prefix the kind/id asset store with /asset (#239)
- Address CodeQL findings - workflow permissions, path injection (#242)
- *(k8s)* Remove HPA and PDB from dev overlay
- *(ci)* Host coverage badge on GitHub Pages, not a branch commit (#253)
- *(ci)* Filter tox exec noise out of the coverage badge percentage (#254)
- Volume mounts
- Namespace

### 🚜 Refactor

- Rename unused LIBRARY_API_BASE_URL constant to SHELF_API_BASE_URL (#259)

### 📚 Documentation

- *(k8s)* Point Ingress comment at main-web as DNS annotation owner (#250)

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop (one-time reconciliation)
- *(release)* Merge master into develop after v0.1.1
- *(release)* Merge master into develop after v0.2.0
- Remove replicas patch
- *(release)* Merge master into develop after v0.2.1
- Local (#257)
- Use default storage class for local
- Build arm64 image alongside amd64
- Fix memory spec
- Clean up files
- Remove NewRelic
- Update hostnames
- Update ingress config
- Update config
- *(kubernetes)* Move fully into sweetrpg-assets, own cache instance
## [0.2.1] - 2026-07-27

### 🚀 Features

- *(tooling)* Move to Python 3.14 and uv (#233)
- Add new images

### 🐛 Bug Fixes

- *(ci)* Docs job's uv install fails against a uv-managed Python (#234)
- *(ci)* Don't create a second venv on top of setup-uv's own (#235)
- *(ci)* Validate PRs into master too, not just develop (#238)
- Prefix the kind/id asset store with /asset (#239)
- Address CodeQL findings - workflow permissions, path injection (#242)
- *(k8s)* Scale replicas to 1 to relieve node disk pressure (#243)

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop (one-time reconciliation)
- *(release)* Merge master into develop after v0.1.1
- *(release)* Merge master into develop after v0.2.0
- Remove replicas patch
## [0.2.0] - 2026-07-27

### 🚀 Features

- *(tooling)* Move to Python 3.14 and uv (#233)
- Add new images

### 🐛 Bug Fixes

- *(ci)* Docs job's uv install fails against a uv-managed Python (#234)
- *(ci)* Don't create a second venv on top of setup-uv's own (#235)
- *(ci)* Validate PRs into master too, not just develop (#238)
- Prefix the kind/id asset store with /asset (#239)

### ⚙️ Miscellaneous Tasks

- *(release)* Merge master into develop (one-time reconciliation)
- *(release)* Merge master into develop after v0.1.1
## [0.1.1] - 2026-07-26

### 🚀 Features

- *(static)* Serve shared frontend static assets
- *(release)* Adopt the platform's real release workflow
- *(tooling)* Move to Python 3.14 and uv (#233)

### 🐛 Bug Fixes

- *(kubernetes)* Drop DestinationRule, no working Istio webhook for it
- *(kubernetes)* Add missing REDIS_HOST to the common ConfigMap
- *(kubernetes)* Add Ingress, drop unreachable LoadBalancer Service
- *(web)* Replace broken landing page with a real placeholder
- *(packaging)* Bundle static/ into built wheels via MANIFEST.in
- *(ci)* Docs job's uv install fails against a uv-managed Python (#234)
- *(ci)* Don't create a second venv on top of setup-uv's own (#235)
- *(kubernetes)* Drop DestinationRule from release
- *(kubernetes)* Add missing REDIS_HOST into release
- *(kubernetes)* Add Ingress into release
- *(web)* Landing page placeholder into release

### ⚙️ Miscellaneous Tasks

- *(release)* 0.1.0
- *(release)* Shared frontend static assets
- *(release)* Merge master into develop (one-time reconciliation)
## [0.1.0] - 2026-07-26

### 🚀 Features

- *(static)* Serve shared frontend static assets
- *(release)* Adopt the platform's real release workflow

### 🐛 Bug Fixes

- *(kubernetes)* Drop DestinationRule, no working Istio webhook for it
- *(kubernetes)* Add missing REDIS_HOST to the common ConfigMap
- *(kubernetes)* Add Ingress, drop unreachable LoadBalancer Service
- *(web)* Replace broken landing page with a real placeholder
- *(packaging)* Bundle static/ into built wheels via MANIFEST.in
# Changelog

<!--next-version-placeholder-->

## v0.0.31 (2022-07-31)


## v0.0.30 (2022-07-31)


## v0.0.29 (2022-07-30)


## v0.0.28 (2022-07-30)


## v0.0.27 (2022-01-15)


## v0.0.26 (2021-12-27)


## v0.0.25 (2021-12-11)


## v0.0.24 (2021-12-06)


## v0.0.23 (2021-11-13)


## v0.0.22 (2021-11-13)


## v0.0.21 (2021-11-13)


## v0.0.20 (2021-11-13)


## v0.0.19 (2021-11-13)


## v0.0.18 (2021-11-12)


## v0.0.17 (2021-11-12)


## v0.0.16 (2021-11-12)


## v0.0.15 (2021-11-12)


## v0.0.14 (2021-11-12)


## v0.0.13 (2021-11-11)


## v0.0.12 (2021-11-11)


## v0.0.11 (2021-11-11)


## v0.0.10 (2021-11-11)


## v0.0.9 (2021-11-11)


## v0.0.8 (2021-11-11)


## v0.0.7 (2021-11-11)


## v0.0.6 (2021-11-11)


## v0.0.5 (2021-11-11)


## v0.0.4 (2021-11-11)


## v0.0.3 (2021-11-11)


## v0.0.2 (2021-11-06)


## v0.0.1 (2021-11-04)
