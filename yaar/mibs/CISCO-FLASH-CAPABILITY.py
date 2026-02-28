# SNMP MIB module (CISCO-FLASH-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FLASH-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:44 2026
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

ciscoFlashCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 222)
)
if mibBuilder.loadTexts:
    ciscoFlashCapability.setRevisions(
        ("2008-01-18 00:00",
         "2004-04-01 00:00",
         "2003-10-21 00:00",
         "2001-09-25 12:34")
    )
if mibBuilder.loadTexts:
    ciscoFlashCapability.setLastUpdated("200801180000Z")
if mibBuilder.loadTexts:
    ciscoFlashCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFlashCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoFlashCapability.setDescription("Agent capabilities for CISCO-FLASH-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoFlashCapabilityV12R00S = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 1)
)
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R00S.setProductRelease("Cisco IOS 12.0S")
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R00S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R00S.setDescription("CISCO-FLASH-MIB capabilities")

ciscoFlashCapabilityV12R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 2)
)
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R01.setProductRelease("Cisco IOS 12.1")
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R01.setDescription("CISCO-FLASH-MIB capabilities")

ciscoFlashCapabilityV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 3)
)
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R02.setProductRelease("Cisco IOS 12.2")
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashCapabilityV12R02.setDescription("CISCO-FLASH-MIB capabilities")

ciscoFlashMibCapCatOSV7R0501Cat4k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 4)
)
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat4k.setProductRelease("Cisco CatOS 7.5(1) on  Catalyst 4000.")
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat4k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat4k.setDescription("CISCO-FLASH-MIB capabilities.")

ciscoFlashMibCapCatOSV7R0501Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 5)
)
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat6k.setProductRelease("Cisco CatOS 7.5(1) on Catalyst 6000.")
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV7R0501Cat6k.setDescription("CISCO-FLASH-MIB capabilities.")

ciscoFlashMibCapV12R0113ECat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 6)
)
if mibBuilder.loadTexts:
    ciscoFlashMibCapV12R0113ECat6K.setProductRelease("""\
Cisco IOS 12.1(13E) on Catalyst 6000/6500 and Cisco
                7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoFlashMibCapV12R0113ECat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMibCapV12R0113ECat6K.setDescription("CISCO-FLASH-MIB capabilities.")

ciscoFlashMibCapCatOSV08R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 7)
)
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV08R0301.setProductRelease("""\
Cisco CatOS 8.3(1)on Catalyst 6000/6500
                and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV08R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMibCapCatOSV08R0301.setDescription("CISCO-FLASH-MIB capabilities.")

ciscoFlashMibCapXRV03R06PCRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 222, 8)
)
if mibBuilder.loadTexts:
    ciscoFlashMibCapXRV03R06PCRS1.setProductRelease("Cisco IOS XR 3.6 on CRS-1")
if mibBuilder.loadTexts:
    ciscoFlashMibCapXRV03R06PCRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFlashMibCapXRV03R06PCRS1.setDescription("CISCO-FLASH-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FLASH-CAPABILITY",
    **{"ciscoFlashCapability": ciscoFlashCapability,
       "ciscoFlashCapabilityV12R00S": ciscoFlashCapabilityV12R00S,
       "ciscoFlashCapabilityV12R01": ciscoFlashCapabilityV12R01,
       "ciscoFlashCapabilityV12R02": ciscoFlashCapabilityV12R02,
       "ciscoFlashMibCapCatOSV7R0501Cat4k": ciscoFlashMibCapCatOSV7R0501Cat4k,
       "ciscoFlashMibCapCatOSV7R0501Cat6k": ciscoFlashMibCapCatOSV7R0501Cat6k,
       "ciscoFlashMibCapV12R0113ECat6K": ciscoFlashMibCapV12R0113ECat6K,
       "ciscoFlashMibCapCatOSV08R0301": ciscoFlashMibCapCatOSV08R0301,
       "ciscoFlashMibCapXRV03R06PCRS1": ciscoFlashMibCapXRV03R06PCRS1}
)
