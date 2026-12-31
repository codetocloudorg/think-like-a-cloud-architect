# Chapter 5: Landing zones

The book compares two ways to build a shared network. Microsoft keeps the code for both, so this folder links to it instead of copying it.

| Design | Who runs the hub | Bicep | Terraform |
|---|---|---|---|
| Hub and spoke | You | [hubnetworking](https://github.com/Azure/alz-bicep-accelerator/tree/main/templates/networking/hubnetworking) | [hub-and-spoke-vnet.tfvars](https://github.com/Azure/alz-terraform-accelerator/blob/main/templates/platform_landing_zone/examples/full-single-region/hub-and-spoke-vnet.tfvars) |
| Azure Virtual WAN | Microsoft | [virtualwan](https://github.com/Azure/alz-bicep-accelerator/tree/main/templates/networking/virtualwan) | [virtual-wan.tfvars](https://github.com/Azure/alz-terraform-accelerator/blob/main/templates/platform_landing_zone/examples/full-single-region/virtual-wan.tfvars) |

Start with the [accelerator guide](https://azure.github.io/Azure-Landing-Zones/accelerator/), which explains the order to do things in.

**Watch for the cost.** Left as they are, these examples create a firewall, gateways and a protection plan against flooding attacks. All of those start charging straight away. Read the settings, switch off what you don't need, and price what's left before you deploy.
