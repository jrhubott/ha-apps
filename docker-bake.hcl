# Builds one channel's image. The workflow checks out the server fork into ./server (with its
# wheel in server/dist) and the plugins into ./plugin, and puts the frontend wheel
# into ./ha/image before running bake.

variable "IMAGE" {}
variable "CHANNEL" {}
variable "APP_VERSION" {}
variable "APP_NAME" {}
variable "APP_SUMMARY" {}
variable "MASS_VERSION" {}
variable "MASS_REVISION" {}
variable "BASE_IMAGE_VERSION" {}
variable "SERVER_REF" {}
variable "FRONTEND_REF" {}
variable "PLUGIN_REF" {}
variable "SOURCE_URL" {}
# empty for a channel that still has the plugins built in
variable "CATALOG_URL" { default = "" }
variable "CATALOG_PLUGINS" { default = "" }

target "server" {
  context    = "server"
  dockerfile = "Dockerfile"
  platforms  = ["linux/amd64", "linux/arm64"]
  args = {
    MASS_VERSION       = MASS_VERSION
    MASS_REVISION      = MASS_REVISION
    MASS_WHEEL_SHA256  = ""
    BASE_IMAGE_VERSION = BASE_IMAGE_VERSION
  }
}

target "app" {
  context    = "ha/image"
  dockerfile = "Dockerfile"
  contexts = {
    server = "target:server"
    plugin = "plugin"
  }
  platforms = ["linux/amd64", "linux/arm64"]
  args = {
    APP_VERSION  = APP_VERSION
    APP_NAME     = APP_NAME
    APP_SUMMARY  = APP_SUMMARY
    MASS_VERSION = MASS_VERSION
    CHANNEL      = CHANNEL
    SERVER_REF   = SERVER_REF
    FRONTEND_REF = FRONTEND_REF
    PLUGIN_REF   = PLUGIN_REF
    SOURCE_URL   = SOURCE_URL
    CATALOG_URL     = CATALOG_URL
    CATALOG_PLUGINS = CATALOG_PLUGINS
  }
  tags = ["${IMAGE}:${APP_VERSION}", "${IMAGE}:${CHANNEL}"]
  output = ["type=registry"]
}
