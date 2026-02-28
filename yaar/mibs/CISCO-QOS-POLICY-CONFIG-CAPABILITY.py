# SNMP MIB module (CISCO-QOS-POLICY-CONFIG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-QOS-POLICY-CONFIG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:12 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoQosPolicyConfigCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 363)
)
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigCapability.setRevisions(
        ("2007-06-28 00:00",
         "2003-10-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigCapability.setLastUpdated("200706280000Z")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoQosPolicyConfigCapability.setDescription("The Agent capabilities for CISCO-QOS-POLICY-CONFIG-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cqpcCapabilityCatOSV08R0101Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 363, 1)
)
if mibBuilder.loadTexts:
    cqpcCapabilityCatOSV08R0101Cat6k.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                      and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cqpcCapabilityCatOSV08R0101Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqpcCapabilityCatOSV08R0101Cat6k.setDescription("CISCO-QOS-POLICY-CONFIG-MIB capabilities.")

cqpcCapabilityV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 363, 2)
)
if mibBuilder.loadTexts:
    cqpcCapabilityV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         devices.""")
if mibBuilder.loadTexts:
    cqpcCapabilityV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cqpcCapabilityV12R0233SXHPCat6k.setDescription("CISCO-QOS-POLICY-CONFIG-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-QOS-POLICY-CONFIG-CAPABILITY",
    **{"ciscoQosPolicyConfigCapability": ciscoQosPolicyConfigCapability,
       "cqpcCapabilityCatOSV08R0101Cat6k": cqpcCapabilityCatOSV08R0101Cat6k,
       "cqpcCapabilityV12R0233SXHPCat6k": cqpcCapabilityV12R0233SXHPCat6k}
)
