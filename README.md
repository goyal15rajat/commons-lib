# commons

A Python library providing common elements for service development, such as CORS headers and versioning utilities. This package is designed to help you standardize CORS settings across your services and easily fetch library version information.

## Features
- **CORS Headers & Whitelist**: Predefined CORS headers and whitelist for use in your web services.
- **Version Utility**: Simple function to fetch the library version.

## Installation

```bash
uv pip install .
```
Or add to your `requirements.txt` if published to a package index.

## Build

To build the library (for publishing or distribution):

```bash
uv pip install --upgrade build
uv -m build
```
This will generate distribution files in the `dist/` directory.

## Usage

```python
from commons import SERVICE_CORS_HEADERS, SERVICE_CORS_WHITELIST, get_version

# Get CORS headers
print(SERVICE_CORS_HEADERS)

# Get CORS whitelist
print(SERVICE_CORS_WHITELIST)

# Get library version
print(get_version())
```

## Environment Variables
- `CORS_EXTRA_HEADERS`: Comma-separated list of extra CORS headers to add.
- `CORS_EXTRA_WHITELIST`: Comma-separated list of extra origins to whitelist.

You can use a `.env` file or set these variables in your environment.

## Example `.env`
```
CORS_EXTRA_HEADERS=X-Custom-Header1,X-Custom-Header2
CORS_EXTRA_WHITELIST=https://mydomain.com,https://another.com
```

## License
MIT
