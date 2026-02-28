# SNMP MIB module (CISCO-RFC1213-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RFC1213-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:15 2026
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

ciscoRFC1213Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 101)
)
if mibBuilder.loadTexts:
    ciscoRFC1213Capability.setRevisions(
        ("2003-10-27 16:00",
         "2001-09-08 16:00",
         "1994-08-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRFC1213Capability.setLastUpdated("200310271600Z")
if mibBuilder.loadTexts:
    ciscoRFC1213Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRFC1213Capability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRFC1213Capability.setDescription("Agent capabilities for the RFC1213-MIB (MIB-II)")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRFC1213CapabilityV10R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 101, 1)
)
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV10R02.setProductRelease("Cisco IOS 10.2")
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV10R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV10R02.setDescription("RFC 1213 (MIB II) capabilities")

ciscoRFC1213CapabilityV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 101, 2)
)
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R02.setProductRelease("Cisco IOS 12.2")
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R02.setDescription("RFC 1213 (MIB II) capabilities")

ciscoRFC1213CapabilityV12R00S = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 101, 3)
)
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R00S.setProductRelease("Cisco IOS 12.0S")
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R00S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R00S.setDescription("RFC 1213 (MIB II) capabilities")

ciscoRFC1213CapabilityV12R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 101, 4)
)
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R01.setProductRelease("Cisco IOS 12.1")
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1213CapabilityV12R01.setDescription("RFC 1213 (MIB II) capabilities")

ciscoRFC1213CapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 101, 5)
)
if mibBuilder.loadTexts:
    ciscoRFC1213CapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    ciscoRFC1213CapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1213CapCatOSV08R0101.setDescription("RFC1213-MIB agent capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RFC1213-CAPABILITY",
    **{"ciscoRFC1213Capability": ciscoRFC1213Capability,
       "ciscoRFC1213CapabilityV10R02": ciscoRFC1213CapabilityV10R02,
       "ciscoRFC1213CapabilityV12R02": ciscoRFC1213CapabilityV12R02,
       "ciscoRFC1213CapabilityV12R00S": ciscoRFC1213CapabilityV12R00S,
       "ciscoRFC1213CapabilityV12R01": ciscoRFC1213CapabilityV12R01,
       "ciscoRFC1213CapCatOSV08R0101": ciscoRFC1213CapCatOSV08R0101}
)
