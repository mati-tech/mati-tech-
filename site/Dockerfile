# Builds the Jaspr server into a small image. Build context: the site/ folder.
FROM dart:stable AS build
WORKDIR /app
COPY pubspec.* ./
RUN dart pub get
COPY . .
RUN dart pub global activate jaspr_cli && dart pub global run jaspr_cli:jaspr build

FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=build /app/build/jaspr/ ./
ENV PORT=8080
EXPOSE 8080
CMD ["./app"]
