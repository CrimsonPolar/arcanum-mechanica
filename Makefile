get = $(shell sed -nE "s/^$(1) *= *[\"']([^\"']*)[\"'].*/\1/p" pack.toml | head -n1)

NAME    := $(call get,name)
VERSION := $(call get,version)
BASE    := $(NAME)$(if $(VERSION),-$(VERSION))

.PHONY: all client server clean

all: client server

client server:
	packwiz curseforge export --side $@ -o "$(BASE)-$@.zip"

clean:
	rm -f "$(BASE)-client.zip" "$(BASE)-server.zip"
