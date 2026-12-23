[app]
title = Space Invaders
package.name = SpaceInvaders
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,jpeg,ogg,wav,mp3,ttf,json

version = 0.1

# Requisitos clave para Pygame en Android
requirements = python3,pygame,pyjnius

# Orientación (landscape = horizontal, portrait = vertical)
orientation = landscape
fullscreen = 1

# Permisos básicos (opcional, dejalo así si no usás internet/archivos)
android.permissions = VIBRATE

# Arquitecturas de celulares modernos (arm64-v8a es obligatorio hoy)
android.archs = arm64-v8a, armeabi-v7a

# API recomendada
android.api = 33
android.minapi = 21
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
