# Linux final project — LVM and Apache web hosting

Student lab on Ubuntu Server 24.04, with a virtual machine, multiple virtual disks and a host-only network. This public source snapshot keeps the Apache virtual-host configuration, static sites, Python data-centre reporting app, service definition and sample network configuration. Main focus: storage management and service recovery.

## Coursework tasks (paraphrased from local project documentation)
- Provision a server VM and separate data disks; implement the storage layout using LVM.
- Host three sites (portfolio, administration manual, shift report) at separate lab addresses and configure web access.
- Use a service unit for the report app and demonstrate fault/recovery and reboot verification in the isolated lab.
- Apply protected administrative access and document the deployment.

## How to reproduce safely
Use a disposable Linux VM with dedicated blank test disks, the Apache configurations as templates and a local Python runtime. Adapt the hostname, filesystem paths, service account and lab IPs before deployment. Install required Apache modules, generate your own local TLS certificate and configure browser name resolution. Do not apply the original partitioning commands to a personal or production computer.

The source snapshot does not include VM disk images, cloud-init credentials, private TLS keys, MFA enrollment material, original reports or videos. The original lab manual contains environment-specific commands; review before use. This is a coursework evidence/source archive rather than an automated installer.

The original Linux final-project guide required selecting **one** project option, including three functional websites, local HTTPS, protected SSH access, explanations and genuine test evidence. Both lab implementations are archived here as skills demonstrations; this does not claim that both counted toward exam credit.
