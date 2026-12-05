# terraforming-chez-moi

![terraforming-chez-moi banner](./assets/banner.webp)

> 🪐 Personal Terraform configuration for shaping and managing my home infrastructure - including my Synology DS415+, self-hosted services, and all the weird experiments that come with being a geek at home.

[![lint](https://img.shields.io/github/actions/workflow/status/ccamel/terraforming-chez-moi/lint-terraform.yml?branch=main&label=lint%20terraform&style=for-the-badge&logo=github)](https://github.com/ccamel/terraforming-chez-moi/actions/workflows/lint-terraform.yml)
[![conventional commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-yellow.svg?style=for-the-badge&logo=conventionalcommits)](https://conventionalcommits.org)
[![License](https://img.shields.io/badge/License-BSD_3--Clause-blue.svg?style=for-the-badge)](https://opensource.org/licenses/BSD-3-Clause)

## Purpose

This repo is exploratory, idiosyncratic, and not intended as a universal template.  
But if you enjoy turning black-box appliances into programmable interfaces - welcome.

## Overview

<!-- BEGIN_DEPLOYED_OVERVIEW -->

This repository manages **17 self-hosted services** on my Synology NAS.

### Runtime Services

| Project          | Service          | Image Repo                              | Image                                                                                    |
| ---------------- | ---------------- | --------------------------------------- | ---------------------------------------------------------------------------------------- |
| `bobine`         | `bobine`         | `denoland/deno`                         | `denoland/deno:debian-2.6.3`                                                             |
| `cloudflared`    | `cloudflared`    | `cloudflare/cloudflared`                | `cloudflare/cloudflared:latest`                                                          |
| `craft`          | `craft`          | `nginx`                                 | `nginx:1.27-alpine`                                                                      |
| `dockge`         | `dockge`         | `louislam/dockge`                       | `louislam/dockge:1`                                                                      |
| `home-assistant` | `home-assistant` | `ghcr.io/home-assistant/home-assistant` | `ghcr.io/home-assistant/home-assistant:stable`                                           |
| `homepage`       | `dockerproxy`    | `ghcr.io/tecnativa/docker-socket-proxy` | `ghcr.io/tecnativa/docker-socket-proxy:v0.4.2`                                           |
| `homepage`       | `homepage`       | `ghcr.io/gethomepage/homepage`          | `ghcr.io/gethomepage/homepage:v1.12.2`                                                   |
| `infra-db`       | `adminer`        | `adminer`                               | `adminer:5.3.0`                                                                          |
| `infra-db`       | `postgres`       | `bitnamilegacy/postgresql`              | `bitnamilegacy/postgresql:17.5.0`                                                        |
| `mqtt`           | `mosquitto`      | `eclipse-mosquitto`                     | `eclipse-mosquitto:2.0.22`                                                               |
| `n8n`            | `n8n`            | `n8nio/n8n`                             | `n8nio/n8n:2.1.5-amd64`                                                                  |
| `satsale`        | `satsale`        | `ghcr.io/ccamel/satsale`                | `ghcr.io/ccamel/satsale:9fb7e32`                                                         |
| `transmission`   | `gluetun`        | `qmcgaw/gluetun`                        | `qmcgaw/gluetun@sha256:c2ee4191762fca6b6a3c3359a731198a95d9c9af4db32d466e223bf3a84e779b` |
| `transmission`   | `port-sync`      | `ghcr.io/ccamel/transmission-mail`      | `ghcr.io/ccamel/transmission-mail:4.0.6-r0-ls248`                                        |
| `zeroclaw-cyrus` | `zeroclaw`       | `ghcr.io/ccamel/zeroclaw-runtime`       | `ghcr.io/ccamel/zeroclaw-runtime:v0.8.5-ubuntu24.04`                                     |
| `zeroclaw-lior`  | `zeroclaw`       | `ghcr.io/ccamel/zeroclaw-runtime`       | `ghcr.io/ccamel/zeroclaw-runtime:v0.8.5-ubuntu24.04`                                     |
| `zwave-js-ui`    | `zwave-js-ui`    | `zwavejs/zwave-js-ui`                   | `zwavejs/zwave-js-ui:latest`                                                             |

### Platform Building Blocks

- Infrastructure state is managed by `Terraform` via `synology-community/synology` (~> 0.4).
- Runtime is rendered as Docker Compose stacks and applied remotely over SSH via `Ansible`.
- Synology-specific state is mostly limited to DSM folders provisioned through Terraform.
- Runtime technologies currently in play: `adminer`, `cloudflared`, `deno`, `docker-socket-proxy`, `dockge`, `eclipse-mosquitto`, `gluetun`, `home-assistant`, `homepage`, `n8n`, `nginx`, `postgresql`, `satsale`, `transmission-mail`, `zeroclaw-runtime`, `zwave-js-ui`.
- Shared runtime networks: `docker_net`, `edge`, `infra`.
<!-- END_DEPLOYED_OVERVIEW -->

## Philosophy

This repository implements a simple GitOps approach for managing my home infrastructure: desired state is defined in [Terraform](https://developer.hashicorp.com/terraform), versioned in Git, and applied through automated workflows.

## Cloudflare Tunnel

A Cloudflare Tunnel connector is deployed as a Compose stack. Public routes and access policies are configured outside this repository.

## Usage

This project uses [`just`](https://github.com/casey/just) as a command runner.

`apply` and `destroy` expect `Ansible` on the local machine plus SSH access to the NAS.

To see the available recipes, run: `just -l`.

<!-- BEGIN_JUST_RECIPES -->

```text
Available recipes:
    apply *args     # Apply infrastructure changes
    check-fmt       # Check Terraform code formatting
    default         # Default recipe
    destroy         # Destroy infrastructure
    fmt             # Format Terraform code
    init            # Initialize Terraform backend
    plan *args      # Plan infrastructure changes
    secrets-decrypt # Decrypt deployment variables, replacing .env
    secrets-edit    # Edit encrypted deployment variables
    tools           # Ensure required tools are available for recipes in this Justfile.
    update-readme   # Update generated README sections
    validate        # Validate Terraform configuration
```

<!-- END_JUST_RECIPES -->

## Built Docker Images

<!-- BEGIN_BUILT_DOCKER_IMAGES -->

Docker images are defined under `docker/<image-name>/<image-tag>/Dockerfile`.

These are the image build contexts currently present in the repo:

| Image               | Tag                  | Platforms                              | Package                                                                                                                                 | Dockerfile                                                                                                       |
| ------------------- | -------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `satsale`           | `9fb7e32`            | `linux/amd64`                          | [`ghcr.io/ccamel/satsale:9fb7e32`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/satsale)                              | [`docker/satsale/9fb7e32/Dockerfile`](docker/satsale/9fb7e32/Dockerfile)                                         |
| `transmission-mail` | `4.0.6-r0-ls248`     | `linux/amd64`                          | [`ghcr.io/ccamel/transmission-mail:4.0.6-r0-ls248`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/transmission-mail)   | [`docker/transmission-mail/4.0.6-r0-ls248/Dockerfile`](docker/transmission-mail/4.0.6-r0-ls248/Dockerfile)       |
| `zeroclaw-runtime`  | `v0.6.8-ubuntu24.04` | `linux/amd64,linux/arm64,linux/arm/v7` | [`ghcr.io/ccamel/zeroclaw-runtime:v0.6.8-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.6.8-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.6.8-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.6.9-ubuntu24.04` | `linux/amd64,linux/arm64,linux/arm/v7` | [`ghcr.io/ccamel/zeroclaw-runtime:v0.6.9-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.6.9-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.6.9-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.7.3-ubuntu24.04` | `linux/amd64`                          | [`ghcr.io/ccamel/zeroclaw-runtime:v0.7.3-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.7.3-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.7.3-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.7.5-ubuntu24.04` | `linux/amd64`                          | [`ghcr.io/ccamel/zeroclaw-runtime:v0.7.5-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.7.5-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.7.5-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.8.0-ubuntu24.04` | `linux/amd64`                          | [`ghcr.io/ccamel/zeroclaw-runtime:v0.8.0-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.8.0-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.8.0-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.8.4-ubuntu24.04` | `linux/amd64`                          | [`ghcr.io/ccamel/zeroclaw-runtime:v0.8.4-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.8.4-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.8.4-ubuntu24.04/Dockerfile) |
| `zeroclaw-runtime`  | `v0.8.5-ubuntu24.04` | `linux/amd64`                          | [`ghcr.io/ccamel/zeroclaw-runtime:v0.8.5-ubuntu24.04`](https://github.com/ccamel/terraforming-chez-moi/pkgs/container/zeroclaw-runtime) | [`docker/zeroclaw-runtime/v0.8.5-ubuntu24.04/Dockerfile`](docker/zeroclaw-runtime/v0.8.5-ubuntu24.04/Dockerfile) |

<!-- END_BUILT_DOCKER_IMAGES -->

## Terraform Details

<!-- BEGIN_TF_DOCS -->

### Requirements

| Name                                                                  | Version |
| --------------------------------------------------------------------- | ------- |
| <a name="requirement_synology"></a> [synology](#requirement_synology) | ~> 0.4  |

### Providers

| Name                                                            | Version |
| --------------------------------------------------------------- | ------- |
| <a name="provider_synology"></a> [synology](#provider_synology) | 0.6.11  |

### Modules

| Name                                                                          | Source                  | Version |
| ----------------------------------------------------------------------------- | ----------------------- | ------- |
| <a name="module_bobine"></a> [bobine](#module_bobine)                         | ./modules/compose_stack | n/a     |
| <a name="module_cloudflared"></a> [cloudflared](#module_cloudflared)          | ./modules/compose_stack | n/a     |
| <a name="module_craft"></a> [craft](#module_craft)                            | ./modules/compose_stack | n/a     |
| <a name="module_dockge"></a> [dockge](#module_dockge)                         | ./modules/compose_stack | n/a     |
| <a name="module_home_assistant"></a> [home_assistant](#module_home_assistant) | ./modules/compose_stack | n/a     |
| <a name="module_homepage"></a> [homepage](#module_homepage)                   | ./modules/compose_stack | n/a     |
| <a name="module_infra_db"></a> [infra_db](#module_infra_db)                   | ./modules/compose_stack | n/a     |
| <a name="module_mqtt"></a> [mqtt](#module_mqtt)                               | ./modules/compose_stack | n/a     |
| <a name="module_n8n"></a> [n8n](#module_n8n)                                  | ./modules/compose_stack | n/a     |
| <a name="module_satsale"></a> [satsale](#module_satsale)                      | ./modules/compose_stack | n/a     |
| <a name="module_transmission"></a> [transmission](#module_transmission)       | ./modules/compose_stack | n/a     |
| <a name="module_zeroclaw_cyrus"></a> [zeroclaw_cyrus](#module_zeroclaw_cyrus) | ./modules/zeroclaw      | n/a     |
| <a name="module_zeroclaw_lior"></a> [zeroclaw_lior](#module_zeroclaw_lior)    | ./modules/zeroclaw      | n/a     |
| <a name="module_zwave_js_ui"></a> [zwave_js_ui](#module_zwave_js_ui)          | ./modules/compose_stack | n/a     |

### Resources

| Name                                                                                                                                                              | Type     |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| [synology_filestation_folder.bobine_local](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)          | resource |
| [synology_filestation_folder.cloudflared](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)           | resource |
| [synology_filestation_folder.craft_config](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)          | resource |
| [synology_filestation_folder.craft_data](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)            | resource |
| [synology_filestation_folder.dockge_data](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)           | resource |
| [synology_filestation_folder.home_assistant_config](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder) | resource |
| [synology_filestation_folder.homepage_config](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)       | resource |
| [synology_filestation_folder.infra_db_pgdata](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)       | resource |
| [synology_filestation_folder.mqtt_data](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)             | resource |
| [synology_filestation_folder.n8n_data](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)              | resource |
| [synology_filestation_folder.satsale_data](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)          | resource |
| [synology_filestation_folder.transmission_config](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)   | resource |
| [synology_filestation_folder.zwave_js_ui_store](https://registry.terraform.io/providers/synology-community/synology/latest/docs/resources/filestation_folder)     | resource |

### Inputs

| Name                                                                                                                                       | Description                                                                              | Type     | Default                                                                                    | Required |
| ------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------ | :------: |
| <a name="input_adminer_url"></a> [adminer_url](#input_adminer_url)                                                                         | Browser-visible URL for Adminer, without a trailing slash                                | `string` | n/a                                                                                        |   yes    |
| <a name="input_bobine_ed25519_private_key_hex"></a> [bobine_ed25519_private_key_hex](#input_bobine_ed25519_private_key_hex)                | Ed25519 private key hex for bobine                                                       | `string` | n/a                                                                                        |   yes    |
| <a name="input_bobine_ed25519_public_key_hex"></a> [bobine_ed25519_public_key_hex](#input_bobine_ed25519_public_key_hex)                   | Ed25519 public key hex for bobine                                                        | `string` | n/a                                                                                        |   yes    |
| <a name="input_bobine_url"></a> [bobine_url](#input_bobine_url)                                                                            | Browser-visible URL for bobine, without a trailing slash                                 | `string` | n/a                                                                                        |   yes    |
| <a name="input_cloudflared_image"></a> [cloudflared_image](#input_cloudflared_image)                                                       | Cloudflare Tunnel connector image                                                        | `string` | `"cloudflare/cloudflared:latest"`                                                          |    no    |
| <a name="input_cloudflared_tunnel_token"></a> [cloudflared_tunnel_token](#input_cloudflared_tunnel_token)                                  | Token for the remotely managed Cloudflare Tunnel                                         | `string` | n/a                                                                                        |   yes    |
| <a name="input_craft_port"></a> [craft_port](#input_craft_port)                                                                            | LAN port on the Synology host for the Craft web applications                             | `number` | `8767`                                                                                     |    no    |
| <a name="input_deploy_ssh_host"></a> [deploy_ssh_host](#input_deploy_ssh_host)                                                             | SSH host used by Ansible to apply rendered Compose stacks on the Synology NAS            | `string` | `null`                                                                                     |    no    |
| <a name="input_deploy_ssh_port"></a> [deploy_ssh_port](#input_deploy_ssh_port)                                                             | SSH port used by Ansible to apply rendered Compose stacks on the Synology NAS            | `number` | `22`                                                                                       |    no    |
| <a name="input_deploy_ssh_private_key_path"></a> [deploy_ssh_private_key_path](#input_deploy_ssh_private_key_path)                         | Path to the SSH private key used by Ansible to reach the Synology NAS                    | `string` | n/a                                                                                        |   yes    |
| <a name="input_deploy_ssh_strict_host_key_checking"></a> [deploy_ssh_strict_host_key_checking](#input_deploy_ssh_strict_host_key_checking) | Whether Ansible should enforce SSH host key checking when deploying Compose stacks       | `bool`   | `false`                                                                                    |    no    |
| <a name="input_deploy_ssh_user"></a> [deploy_ssh_user](#input_deploy_ssh_user)                                                             | SSH user used by Ansible to apply rendered Compose stacks on the Synology NAS            | `string` | `null`                                                                                     |    no    |
| <a name="input_designcraft_sha256"></a> [designcraft_sha256](#input_designcraft_sha256)                                                    | SHA-256 of the DesignCraft web release archive                                           | `string` | `"8c7359147ee37299e06c3b3a1bac14bdae28abe1f69f6c0a05522358959ddaa9"`                       |    no    |
| <a name="input_designcraft_version"></a> [designcraft_version](#input_designcraft_version)                                                 | DesignCraft WebAssembly release to install                                               | `string` | `"0.22.0"`                                                                                 |    no    |
| <a name="input_dockge_url"></a> [dockge_url](#input_dockge_url)                                                                            | Browser-visible URL for Dockge, without a trailing slash                                 | `string` | n/a                                                                                        |   yes    |
| <a name="input_dsm_host"></a> [dsm_host](#input_dsm_host)                                                                                  | The hostname of my Synology DSM instance                                                 | `string` | n/a                                                                                        |   yes    |
| <a name="input_dsm_password"></a> [dsm_password](#input_dsm_password)                                                                      | DSM password                                                                             | `string` | n/a                                                                                        |   yes    |
| <a name="input_dsm_user"></a> [dsm_user](#input_dsm_user)                                                                                  | DSM username                                                                             | `string` | n/a                                                                                        |   yes    |
| <a name="input_dsm_volume_projects"></a> [dsm_volume_projects](#input_dsm_volume_projects)                                                 | Root path for projects volume on DSM                                                     | `string` | `"/projects"`                                                                              |    no    |
| <a name="input_home_assistant_image"></a> [home_assistant_image](#input_home_assistant_image)                                              | Home Assistant Container image                                                           | `string` | `"ghcr.io/home-assistant/home-assistant:stable"`                                           |    no    |
| <a name="input_home_assistant_url"></a> [home_assistant_url](#input_home_assistant_url)                                                    | Browser-visible URL for Home Assistant, without a trailing slash                         | `string` | n/a                                                                                        |   yes    |
| <a name="input_homepage_allowed_hosts"></a> [homepage_allowed_hosts](#input_homepage_allowed_hosts)                                        | Comma-separated hostnames and host:port values allowed by Homepage                       | `string` | n/a                                                                                        |   yes    |
| <a name="input_homepage_docker_socket_proxy_image"></a> [homepage_docker_socket_proxy_image](#input_homepage_docker_socket_proxy_image)    | Docker socket proxy image used by Homepage                                               | `string` | `"ghcr.io/tecnativa/docker-socket-proxy:v0.4.2"`                                           |    no    |
| <a name="input_homepage_image"></a> [homepage_image](#input_homepage_image)                                                                | Homepage Docker image                                                                    | `string` | `"ghcr.io/gethomepage/homepage:v1.12.2"`                                                   |    no    |
| <a name="input_homepage_url"></a> [homepage_url](#input_homepage_url)                                                                      | Browser-visible URL for Homepage, without a trailing slash                               | `string` | n/a                                                                                        |   yes    |
| <a name="input_mqtt_homeassistant_password"></a> [mqtt_homeassistant_password](#input_mqtt_homeassistant_password)                         | MQTT password for Home Assistant                                                         | `string` | n/a                                                                                        |   yes    |
| <a name="input_mqtt_published_port"></a> [mqtt_published_port](#input_mqtt_published_port)                                                 | Published localhost port for the MQTT broker                                             | `number` | `1883`                                                                                     |    no    |
| <a name="input_n8n_encryption_key"></a> [n8n_encryption_key](#input_n8n_encryption_key)                                                    | Encryption key for n8n sensitive data                                                    | `string` | `"my-32-character-random-string"`                                                          |    no    |
| <a name="input_n8n_host"></a> [n8n_host](#input_n8n_host)                                                                                  | Host/IP that n8n should bind to (passed to the container as N8N_HOST)                    | `string` | `"0.0.0.0"`                                                                                |    no    |
| <a name="input_n8n_postgres_db"></a> [n8n_postgres_db](#input_n8n_postgres_db)                                                             | PostgreSQL database name for n8n                                                         | `string` | `"n8n-db-name"`                                                                            |    no    |
| <a name="input_n8n_postgres_password"></a> [n8n_postgres_password](#input_n8n_postgres_password)                                           | PostgreSQL password for n8n                                                              | `string` | `"n8n-db-password"`                                                                        |    no    |
| <a name="input_n8n_postgres_user"></a> [n8n_postgres_user](#input_n8n_postgres_user)                                                       | PostgreSQL username for n8n                                                              | `string` | `"n8n-db-user"`                                                                            |    no    |
| <a name="input_n8n_url"></a> [n8n_url](#input_n8n_url)                                                                                     | Browser-visible URL for n8n, without a trailing slash                                    | `string` | n/a                                                                                        |   yes    |
| <a name="input_n8n_webhook_url"></a> [n8n_webhook_url](#input_n8n_webhook_url)                                                             | Public URL for n8n webhooks                                                              | `string` | `"localhost:5678"`                                                                         |    no    |
| <a name="input_pdfcraft_sha256"></a> [pdfcraft_sha256](#input_pdfcraft_sha256)                                                             | SHA-256 of the PdfCraft web release archive                                              | `string` | `"b5e754838b000e4ad1633cfe9f73b268a3a1dc905ffcfbfdbadd530c9358dedb"`                       |    no    |
| <a name="input_pdfcraft_version"></a> [pdfcraft_version](#input_pdfcraft_version)                                                          | PdfCraft WebAssembly release to install                                                  | `string` | `"0.23.2"`                                                                                 |    no    |
| <a name="input_postgres_password"></a> [postgres_password](#input_postgres_password)                                                       | Password for the PostgreSQL service                                                      | `string` | `"postgres-password"`                                                                      |    no    |
| <a name="input_postgres_user"></a> [postgres_user](#input_postgres_user)                                                                   | Username for the PostgreSQL service                                                      | `string` | `"postgres-user"`                                                                          |    no    |
| <a name="input_satsale_bip"></a> [satsale_bip](#input_satsale_bip)                                                                         | Account derivation used by the SatSale wallet: BIP44, BIP84 or BIP86                     | `string` | `"BIP84"`                                                                                  |    no    |
| <a name="input_satsale_gid"></a> [satsale_gid](#input_satsale_gid)                                                                         | Numeric GID of the deployment user owning the SatSale data                               | `number` | n/a                                                                                        |   yes    |
| <a name="input_satsale_port"></a> [satsale_port](#input_satsale_port)                                                                      | Localhost-only SatSale port on the NAS                                                   | `number` | `8000`                                                                                     |    no    |
| <a name="input_satsale_uid"></a> [satsale_uid](#input_satsale_uid)                                                                         | Numeric UID of the deployment user owning the SatSale data and config                    | `number` | n/a                                                                                        |   yes    |
| <a name="input_satsale_xpub"></a> [satsale_xpub](#input_satsale_xpub)                                                                      | Sensitive account-level mainnet extended public key for SatSale; never use a private key | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_downloads_path"></a> [transmission_downloads_path](#input_transmission_downloads_path)                         | Path used for Transmission downloads                                                     | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_image"></a> [transmission_image](#input_transmission_image)                                                    | Transmission image with the SMTP completion-notification hook                            | `string` | `"ghcr.io/ccamel/transmission-mail:4.0.6-r0-ls248"`                                        |    no    |
| <a name="input_transmission_mail_address"></a> [transmission_mail_address](#input_transmission_mail_address)                               | Sender address for Transmission completion notifications                                 | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_mail_password"></a> [transmission_mail_password](#input_transmission_mail_password)                            | Mail credential for Transmission completion notifications                                | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_notification_to"></a> [transmission_notification_to](#input_transmission_notification_to)                      | Recipient address for Transmission completion notifications                              | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_password"></a> [transmission_password](#input_transmission_password)                                           | Password required by the Transmission RPC interface                                      | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_rpc_published_port"></a> [transmission_rpc_published_port](#input_transmission_rpc_published_port)             | Published localhost port for the Transmission RPC interface                              | `number` | `9091`                                                                                     |    no    |
| <a name="input_transmission_username"></a> [transmission_username](#input_transmission_username)                                           | Username required by the Transmission RPC interface                                      | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_vpn_image"></a> [transmission_vpn_image](#input_transmission_vpn_image)                                        | VPN gateway image routing Transmission through WireGuard                                 | `string` | `"qmcgaw/gluetun@sha256:c2ee4191762fca6b6a3c3359a731198a95d9c9af4db32d466e223bf3a84e779b"` |    no    |
| <a name="input_transmission_vpn_service_provider"></a> [transmission_vpn_service_provider](#input_transmission_vpn_service_provider)       | Gluetun VPN service provider identifier                                                  | `string` | n/a                                                                                        |   yes    |
| <a name="input_transmission_wireguard_private_key"></a> [transmission_wireguard_private_key](#input_transmission_wireguard_private_key)    | WireGuard private key                                                                    | `string` | n/a                                                                                        |   yes    |
| <a name="input_vectorcraft_sha256"></a> [vectorcraft_sha256](#input_vectorcraft_sha256)                                                    | SHA-256 of the VectorCraft web release archive                                           | `string` | `"34c2d50ea1a6638191a45b8805610a26dd0a29327f1e8f8d42e190f752f900ec"`                       |    no    |
| <a name="input_vectorcraft_version"></a> [vectorcraft_version](#input_vectorcraft_version)                                                 | VectorCraft WebAssembly release to install                                               | `string` | `"0.25.2"`                                                                                 |    no    |
| <a name="input_zeroclaw_cyrus_url"></a> [zeroclaw_cyrus_url](#input_zeroclaw_cyrus_url)                                                    | Browser-visible URL for ZeroClaw Cyrus, without a trailing slash                         | `string` | n/a                                                                                        |   yes    |
| <a name="input_zeroclaw_image"></a> [zeroclaw_image](#input_zeroclaw_image)                                                                | Prebuilt ZeroClaw runtime image published to GHCR                                        | `string` | `"ghcr.io/ccamel/zeroclaw-runtime:v0.8.5-ubuntu24.04"`                                     |    no    |
| <a name="input_zeroclaw_lior_url"></a> [zeroclaw_lior_url](#input_zeroclaw_lior_url)                                                       | Browser-visible URL for ZeroClaw Lior, without a trailing slash                          | `string` | n/a                                                                                        |   yes    |
| <a name="input_zwave_js_ui_image"></a> [zwave_js_ui_image](#input_zwave_js_ui_image)                                                       | Z-Wave JS UI image                                                                       | `string` | `"zwavejs/zwave-js-ui:latest"`                                                             |    no    |
| <a name="input_zwave_js_ui_url"></a> [zwave_js_ui_url](#input_zwave_js_ui_url)                                                             | Browser-visible URL for Z-Wave JS UI, without a trailing slash                           | `string` | n/a                                                                                        |   yes    |
| <a name="input_zwave_js_ui_usb_device"></a> [zwave_js_ui_usb_device](#input_zwave_js_ui_usb_device)                                        | Z-Wave USB device path exposed to the Z-Wave JS UI container                             | `string` | `"/dev/ttyUSB0"`                                                                           |    no    |
| <a name="input_zwave_js_ui_ws_published_port"></a> [zwave_js_ui_ws_published_port](#input_zwave_js_ui_ws_published_port)                   | Published port on the Synology host for the Z-Wave JS WebSocket server                   | `number` | `3000`                                                                                     |    no    |

### Outputs

No outputs.

<!-- END_TF_DOCS -->
