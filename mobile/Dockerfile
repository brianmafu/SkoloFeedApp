FROM ghcr.io/cirruslabs/flutter:stable AS build
WORKDIR /app
ARG API_BASE_URL=http://localhost:8000/api/v1
COPY pubspec.yaml analysis_options.yaml ./
RUN flutter create --platforms web --project-name skolofeed_mobile . && flutter pub get
COPY lib ./lib
RUN flutter build web --release --dart-define=API_BASE_URL=$API_BASE_URL
FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/build/web /usr/share/nginx/html
EXPOSE 80
