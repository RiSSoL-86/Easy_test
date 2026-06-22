# Easy Test

Console script for measuring download speed from a URL.

Default test image:

`https://www.learningcontainer.com/wp-content/uploads/2020/07/Large-Sample-Image-download-for-Testing.jpg`

## Run

```bash
poetry install
make env
make run
```

`make env` creates `src/.env` from `src/.env.example`.

Checks:

```bash
make lint
make test
```
