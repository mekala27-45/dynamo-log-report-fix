FROM public.ecr.aws/docker/library/python:3.13-slim-bookworm@sha256:01f42367a0a94ad4bc17111776fd66e3500c1d87c15bbd6055b7371d39c124fb

# pytest and the CTRF plugin are baked into this single image so the verifier
# installs nothing at run time. Pinned to exact versions for reproducibility.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input enters the image. The reference solution and the tests
# are never copied in.
COPY access.log /app/access.log
