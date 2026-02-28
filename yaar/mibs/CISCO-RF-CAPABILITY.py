# SNMP MIB module (CISCO-RF-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RF-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:04 2026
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

ciscoRFCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 999)
)
if mibBuilder.loadTexts:
    ciscoRFCapability.setRevisions(
        ("2003-08-20 00:00",
         "2001-01-04 10:00")
    )
if mibBuilder.loadTexts:
    ciscoRFCapability.setLastUpdated("200308200000Z")
if mibBuilder.loadTexts:
    ciscoRFCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRFCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-rf-mib@cisco.com ")
if mibBuilder.loadTexts:
    ciscoRFCapability.setDescription("Added agent Capabilities for CISCO-RF-MIB shipped as part of the Cisco IOS 12.1 release. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRFCapabilityV12R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 999, 1)
)
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R01.setProductRelease("Cisco IOS 12.1")
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R01.setDescription("Cisco RF MIB capabilities")

ciscoRFCapabilityV12R0111bEXCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 999, 2)
)
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0111bEXCat6k.setProductRelease("""\
Cisco IOS 12.1(11bEX) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0111bEXCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0111bEXCat6k.setDescription("CISCO-RF-MIB capabilities.")

ciscoRFCapabilityV12R0113ECat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 999, 3)
)
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0113ECat6k.setProductRelease("""\
Cisco IOS 12.1(13E) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0113ECat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFCapabilityV12R0113ECat6k.setDescription("CISCO-RF-MIB capabilities.")

ciscoRFCapabilityCatOSV8R0101Cat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 999, 4)
)
if mibBuilder.loadTexts:
    ciscoRFCapabilityCatOSV8R0101Cat6K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoRFCapabilityCatOSV8R0101Cat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFCapabilityCatOSV8R0101Cat6K.setDescription("CISCO-RF-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RF-CAPABILITY",
    **{"ciscoRFCapability": ciscoRFCapability,
       "ciscoRFCapabilityV12R01": ciscoRFCapabilityV12R01,
       "ciscoRFCapabilityV12R0111bEXCat6k": ciscoRFCapabilityV12R0111bEXCat6k,
       "ciscoRFCapabilityV12R0113ECat6k": ciscoRFCapabilityV12R0113ECat6k,
       "ciscoRFCapabilityCatOSV8R0101Cat6K": ciscoRFCapabilityCatOSV8R0101Cat6K}
)
