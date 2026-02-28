# SNMP MIB module (CISCO-DYNAMIC-ARP-INSPECTION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DYNAMIC-ARP-INSPECTION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:59 2026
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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoDynamicArpInspCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 382)
)
if mibBuilder.loadTexts:
    ciscoDynamicArpInspCapability.setRevisions(
        ("2011-03-24 00:00",
         "2010-05-07 00:00",
         "2007-07-02 00:00",
         "2004-01-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDynamicArpInspCapability.setLastUpdated("201103240000Z")
if mibBuilder.loadTexts:
    ciscoDynamicArpInspCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDynamicArpInspCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDynamicArpInspCapability.setDescription("The capabilities description of CISCO-DYNAMIC-ARP-INSPECTION-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cdaiCapabilityCatOSV08R0301Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 382, 1)
)
if mibBuilder.loadTexts:
    cdaiCapabilityCatOSV08R0301Cat6k.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                          and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cdaiCapabilityCatOSV08R0301Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdaiCapabilityCatOSV08R0301Cat6k.setDescription("CISCO-DYNAMIC-ARP-INSPECTION-MIB capabilities.")

cdaiCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 382, 2)
)
if mibBuilder.loadTexts:
    cdaiCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cdaiCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdaiCapV12R0233SXHPCat6k.setDescription("CISCO-DYNAMIC-ARP-INSPECTION-MIB capabilities.")

cdaiCapV12R0254SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 382, 3)
)
if mibBuilder.loadTexts:
    cdaiCapV12R0254SGPCat4K.setProductRelease("Cisco IOS 12.2(54)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cdaiCapV12R0254SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdaiCapV12R0254SGPCat4K.setDescription("CISCO-DYNAMIC-ARP-INSPECTION-MIB capabilities.")

cdaiCapV15R0002SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 382, 4)
)
if mibBuilder.loadTexts:
    cdaiCapV15R0002SGPCat4K.setProductRelease("Cisco IOS 15.0(2)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cdaiCapV15R0002SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdaiCapV15R0002SGPCat4K.setDescription("CISCO-DYNAMIC-ARP-INSPECTION-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DYNAMIC-ARP-INSPECTION-CAPABILITY",
    **{"ciscoDynamicArpInspCapability": ciscoDynamicArpInspCapability,
       "cdaiCapabilityCatOSV08R0301Cat6k": cdaiCapabilityCatOSV08R0301Cat6k,
       "cdaiCapV12R0233SXHPCat6k": cdaiCapV12R0233SXHPCat6k,
       "cdaiCapV12R0254SGPCat4K": cdaiCapV12R0254SGPCat4K,
       "cdaiCapV15R0002SGPCat4K": cdaiCapV15R0002SGPCat4K}
)
