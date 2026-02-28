# SNMP MIB module (CISCO-ENTITY-ASSET-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-ASSET-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:01 2026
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

ciscoEntityAssetCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 300)
)
if mibBuilder.loadTexts:
    ciscoEntityAssetCapability.setRevisions(
        ("2003-09-04 00:00",
         "2003-04-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityAssetCapability.setLastUpdated("200309040000Z")
if mibBuilder.loadTexts:
    ciscoEntityAssetCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityAssetCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com cs-lan-switch-snmp@cisco.com cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityAssetCapability.setDescription("The capabilities description of CISCO-ENTITY-ASSET-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ceAssetCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 300, 1)
)
if mibBuilder.loadTexts:
    ceAssetCapabilityV4R00.setProductRelease("MGX8850 Release 4.0.00")
if mibBuilder.loadTexts:
    ceAssetCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceAssetCapabilityV4R00.setDescription("Entity Asset Agent capabilities for monitoring the asset information of items in the ENTITY-MIB (RFC 2737) entPhysical Table.")

ceAssetCapV12R0214SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 300, 2)
)
if mibBuilder.loadTexts:
    ceAssetCapV12R0214SXCat6K.setProductRelease("""\
Cisco IOS 12.2(14)SX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ceAssetCapV12R0214SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceAssetCapV12R0214SXCat6K.setDescription("CISCO-ENTITY-ASSET-MIB capabilities.")

ceAssetCapCatOSV08R0101Cat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 300, 3)
)
if mibBuilder.loadTexts:
    ceAssetCapCatOSV08R0101Cat6K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ceAssetCapCatOSV08R0101Cat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceAssetCapCatOSV08R0101Cat6K.setDescription("CISCO-ENTITY-ASSET-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-ASSET-CAPABILITY",
    **{"ciscoEntityAssetCapability": ciscoEntityAssetCapability,
       "ceAssetCapabilityV4R00": ceAssetCapabilityV4R00,
       "ceAssetCapV12R0214SXCat6K": ceAssetCapV12R0214SXCat6K,
       "ceAssetCapCatOSV08R0101Cat6K": ceAssetCapCatOSV08R0101Cat6K}
)
