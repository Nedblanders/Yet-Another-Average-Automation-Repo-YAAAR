# SNMP MIB module (CISCO-IMAGE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMAGE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:50 2026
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

ciscoImageMIBCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 580)
)
if mibBuilder.loadTexts:
    ciscoImageMIBCapability.setRevisions(
        ("2009-03-26 00:00",
         "2003-09-15 00:00",
         "1995-01-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoImageMIBCapability.setLastUpdated("200903260000Z")
if mibBuilder.loadTexts:
    ciscoImageMIBCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoImageMIBCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoImageMIBCapability.setDescription("Agent capabilities for CISCO-IMAGE-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoImageMIBCapabilityV10R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 580, 1)
)
if mibBuilder.loadTexts:
    ciscoImageMIBCapabilityV10R01.setProductRelease("Cisco IOS 10.2")
if mibBuilder.loadTexts:
    ciscoImageMIBCapabilityV10R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageMIBCapabilityV10R01.setDescription("ciscoImageMIB capabilites")

ciscoImageCapabilityV12R0119ECat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 580, 2)
)
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0119ECat6K.setProductRelease("""\
Cisco IOS 12.1(19E) on Catalyst 6000/6500
                      and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0119ECat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0119ECat6K.setDescription("CISCO-IMAGE-MIB capabilities.")

ciscoImageCapabilityV12R0217SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 580, 3)
)
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0217SXCat6K.setProductRelease("""\
Cisco IOS 12.2(17SX) on Catalyst 6000/6500
                      and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0217SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageCapabilityV12R0217SXCat6K.setDescription("CISCO-IMAGE-MIB capabilities.")

ciscoImageCapabilityCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 580, 4)
)
if mibBuilder.loadTexts:
    ciscoImageCapabilityCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoImageCapabilityCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageCapabilityCatOSV08R0101.setDescription("CISCO-IMAGE-MIB capabilities.")

ciscoImageCapabilityGssV03R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 580, 5)
)
if mibBuilder.loadTexts:
    ciscoImageCapabilityGssV03R01.setProductRelease("Global Site Selector(GSS) 3.1(0)")
if mibBuilder.loadTexts:
    ciscoImageCapabilityGssV03R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoImageCapabilityGssV03R01.setDescription("CISCO-IMAGE-MIB capabilities for GSS 3.1(0)")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMAGE-CAPABILITY",
    **{"ciscoImageMIBCapability": ciscoImageMIBCapability,
       "ciscoImageMIBCapabilityV10R01": ciscoImageMIBCapabilityV10R01,
       "ciscoImageCapabilityV12R0119ECat6K": ciscoImageCapabilityV12R0119ECat6K,
       "ciscoImageCapabilityV12R0217SXCat6K": ciscoImageCapabilityV12R0217SXCat6K,
       "ciscoImageCapabilityCatOSV08R0101": ciscoImageCapabilityCatOSV08R0101,
       "ciscoImageCapabilityGssV03R01": ciscoImageCapabilityGssV03R01}
)
