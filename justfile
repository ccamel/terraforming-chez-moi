# Load variables from .env if it exists
set dotenv-load := true

# Variables for the mask tool
mask_repository := 'github.com/ThorstenHans/mask'
mask_version    := 'latest'

# Default recipe
default:
    @just --list

# Initialize Terraform backend
init:
    @just terraform-init


# Validate Terraform configuration
validate:
    @terraform validate

# Plan infrastructure changes
plan *args:
    @just mask-stream terraform plan --input=false {{args}}


# Apply infrastructure changes
apply *args:
    @just ensure-ansible
    @just mask-stream terraform apply --input=false {{args}}

# Destroy infrastructure
destroy:
    @just ensure-ansible
    @terraform destroy --input=false -parallelism=1

# Format Terraform code
fmt:
    @terraform fmt -recursive

# Check Terraform code formatting
check-fmt:
    @terraform fmt -check -recursive

# Lint, compile, and test Python scripts
lint-python:
    @ruff check .github/scripts
    @ruff format --check .github/scripts
    @python3 -m compileall .github/scripts
    @python3 -m unittest discover -s .github/scripts -p test_update_dependencies.py

# Update generated README sections
update-readme:
    #!/usr/bin/env bash
    set -euo pipefail
    terraform-docs markdown --output-file README.md --output-mode inject . | sed 's/^/📝 /'
    awk '
    /<!-- BEGIN_JUST_RECIPES -->/ {
        print
        print "``` text"
        system("just -l")
        print "```"
        skip = 1
        next
    }
    /<!-- END_JUST_RECIPES -->/ {
        skip = 0
    }
    !skip
    ' README.md > README.tmp && mv README.tmp README.md
    python3 .github/scripts/render_readme_overview.py README.md
    python3 .github/scripts/render_readme_docker_images.py README.md
    npx prettier@3.0.3 README.md --write | sed 's/^/✨ /'

# Edit encrypted deployment variables
secrets-edit:
    @sops --input-type dotenv --output-type dotenv .env.sops

# Decrypt deployment variables, replacing .env
[confirm("Replace .env with the decrypted secrets?")]
secrets-decrypt:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p .tfsecrets
    tmp="$(mktemp .tfsecrets/env.XXXXXX)"
    trap 'rm -f "$tmp"' EXIT
    sops --decrypt --input-type dotenv --output-type dotenv .env.sops > "$tmp"
    mv "$tmp" .env

# Ensure required tools are available for recipes in this Justfile.
tools:
    @just ensure-mask
    @just ensure-ansible

[private]
mask-stream cmd *args: ensure-mask
    #!/usr/bin/env bash
    set -euo pipefail

    work="$(mktemp -d .mask.XXXX)"
    trap 'rm -rf "$work"' EXIT

    while IFS='=' read -r k v; do
      HOME="$PWD/$work" ./.bin/mask add -- "$v" >/dev/null || true
    done < <(env | grep '^TF_VAR_' || true)

    bash -c "{{cmd}} {{args}}" 2>&1 | HOME="$PWD/$work" ./.bin/mask

[private]
terraform-init:
    #!/usr/bin/env bash
    set -euo pipefail

    : "${TF_BACKEND_R2_ENDPOINT:?TF_BACKEND_R2_ENDPOINT is required}"
    : "${TF_BACKEND_R2_BUCKET:?TF_BACKEND_R2_BUCKET is required}"
    : "${AWS_ACCESS_KEY_ID:?AWS_ACCESS_KEY_ID is required}"
    : "${AWS_SECRET_ACCESS_KEY:?AWS_SECRET_ACCESS_KEY is required}"
    backend_endpoint="${TF_BACKEND_R2_ENDPOINT%/}"
    backend_endpoint="${backend_endpoint%/$TF_BACKEND_R2_BUCKET}"

    backend_config="$(mktemp)"
    trap 'rm -f "$backend_config"' EXIT
    cat > "$backend_config" <<EOF
    bucket = "$TF_BACKEND_R2_BUCKET"
    key = "terraform.tfstate"
    region = "auto"
    endpoints = { s3 = "$backend_endpoint" }
    use_lockfile = true
    use_path_style = true
    skip_credentials_validation = true
    skip_metadata_api_check = true
    skip_region_validation = true
    skip_requesting_account_id = true
    skip_s3_checksum = true
    EOF

    terraform init -input=false -backend-config="$backend_config"

[private]
ensure-mask:
    #!/usr/bin/env bash
    echo "🔍 Checking for 'mask' tool..."
    if [ -f "./.bin/mask" ]; then exit 0; fi
    echo "🚀 Installing 'mask' tool..."
    GOBIN="$(pwd)/.bin" go install {{mask_repository}}@{{mask_version}}

[private]
ensure-ansible:
    #!/usr/bin/env bash
    set -euo pipefail

    echo "🔍 Checking for 'ansible-playbook'..."
    if ! command -v ansible-playbook >/dev/null 2>&1; then
      echo "❌ ansible-playbook is required to deploy Compose stacks remotely."
      echo "   Install Ansible and rerun the command."
      exit 1
    fi

    echo "📦 Ensuring required Ansible collections are installed..."
    ansible-galaxy collection install -r ansible/requirements.yml >/dev/null
