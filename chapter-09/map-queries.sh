#!/usr/bin/env bash
set -euo pipefail

az extension add --name resource-graph

# What do we have, and where is it?
az graph query --first 1000 --graph-query '
  Resources
  | summarize count() by type, location
  | order by type asc'

# Which subnets have no network security group?
az graph query --first 1000 --graph-query '
  Resources
  | where type =~ "microsoft.network/virtualnetworks"
  | mv-expand subnet = properties.subnets
  | where isnull(subnet.properties.networkSecurityGroup)
  | project network = name, subnet = subnet.name'
