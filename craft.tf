resource "synology_filestation_folder" "craft_config" {
  path           = "${var.dsm_volume_projects}/craft/config"
  create_parents = true

  lifecycle {
    prevent_destroy = true
  }
}

resource "synology_filestation_folder" "craft_data" {
  path           = "${var.dsm_volume_projects}/craft/data"
  create_parents = true

  lifecycle {
    prevent_destroy = true
  }
}

module "craft" {
  source = "./modules/compose_stack"

  stack_name                   = "craft"
  project_name                 = "craft"
  remote_dir                   = dirname(synology_filestation_folder.craft_config.real_path)
  ssh_host                     = local.compose_deploy_ssh_host
  ssh_user                     = local.compose_deploy_ssh_user
  ssh_port                     = var.deploy_ssh_port
  ssh_private_key_path         = var.deploy_ssh_private_key_path
  ssh_strict_host_key_checking = var.deploy_ssh_strict_host_key_checking
  compose_yaml = templatefile("${path.module}/templates/craft.compose.yaml.tftpl", {
    port                = var.craft_port
    designcraft_version = var.designcraft_version
    designcraft_sha256  = var.designcraft_sha256
    vectorcraft_version = var.vectorcraft_version
    vectorcraft_sha256  = var.vectorcraft_sha256
    pdfcraft_version    = var.pdfcraft_version
    pdfcraft_sha256     = var.pdfcraft_sha256
  })
  extra_files = {
    "config/nginx.conf" = {
      content = file("${path.module}/templates/craft.nginx.conf")
      mode    = "0644"
    }
    "config/install.sh" = {
      content = file("${path.module}/templates/craft.install.sh")
      mode    = "0644"
    }
  }

  depends_on = [synology_filestation_folder.craft_config, synology_filestation_folder.craft_data]
}
