---
name: proxmox-terraform
description: Provisions Proxmox VE virtual machines on node galactica by cloning Ubuntu 24.04 Template 900 using the bpg/proxmox Terraform provider. Use when creating, updating, or debugging Terraform IaC for dockerhost or k3s nodes.
---

# Proxmox Terraform Provisioning (`galactica`)

## Architecture & Storage Rules
- **Node:** `galactica` (`192.168.1.40`), Proxmox VE 9.3.
- **Base Template:** Clone from `vm_id = 900` (`ubuntu-2404-template`), which already has `qemu-guest-agent` pre-installed and enabled.
- **Storage Mapping:**
  - `local-lvm`: VM OS disks (`scsi0`).
  - `local`: Cloud-Init drive (`initialization.datastore_id = "local"`).
  - `snippets`: Cloud-Init custom user-data files (`snippets:snippets/<filename>`).
- **Networking Gotcha:** LAN DHCP does not reliably answer initial PXE/DHCP requests quickly on this segment. Assign static IPv4 addresses in `initialization.ip_config` for deterministic provisioning and Ansible inventory generation.

## Reference Pattern: Cloning Template 900 (`dockerhost` / `k3s`)

```hcl
resource "proxmox_virtual_environment_vm" "vm" {
  name      = var.vm_name
  vm_id     = var.vm_id
  node_name = "galactica"

  clone {
    vm_id = 900
    full  = true
  }

  scsi_hardware = "virtio-scsi-single"
  boot_order    = ["scsi0"]

  agent {
    enabled = true
  }

  cpu {
    cores = var.cpu_cores
    type  = "x86-64-v2-AES"
  }

  memory {
    dedicated = var.memory_mb
  }

  disk {
    datastore_id = "local-lvm"
    interface    = "scsi0"
    iothread     = true
    discard      = "on"
    size         = var.disk_size_gb
  }

  network_device {
    bridge = "vmbr0"
    model  = "virtio"
  }

  initialization {
    datastore_id = "local"

    ip_config {
      ipv4 {
        address = var.ipv4_cidr # e.g., "192.168.1.50/24"
        gateway = "192.168.1.1"
      }
    }

    dns {
      servers = ["1.1.1.1", "8.8.8.8"]
    }

    user_account {
      username = "ansible"
      keys     = [trimspace(file("~/.ssh/id_ed25519.pub"))]
    }
  }
}
```

## PVE 9.3 Troubleshooting Notes
- **Stuck `terraform destroy`:** If a VM fails to boot, ACPI shutdown hangs and PVE 9.3 `POST .../stop` returns `501`. Stop the guest directly on `galactica` via `qm stop <vmid>` (or `kill <PID>` of `/usr/bin/kvm -id <vmid>`), then re-run `terraform destroy`.
- **Base Image Rebuilds (VM 900 only):** Never rename `.img` files to `.raw`. Upload upstream cloud images to `local` (`content_type = "import"`) with a `.qcow2` extension so `import-from` converts QCOW2 → raw automatically onto `local-lvm`.
