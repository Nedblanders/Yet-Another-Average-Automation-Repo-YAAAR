# SNMP MIB module (CISCO-RFC1406-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RFC1406-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:17 2026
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

ciscoRFC1406Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 102)
)
if mibBuilder.loadTexts:
    ciscoRFC1406Capability.setRevisions(
        ("2002-10-22 00:00",
         "2001-08-17 00:00",
         "1994-08-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRFC1406Capability.setLastUpdated("200210220000Z")
if mibBuilder.loadTexts:
    ciscoRFC1406Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRFC1406Capability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRFC1406Capability.setDescription("Agent capabilities for RFC1406-MIB (DS1 MIB)")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRFC1406CapabilityV10R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 102, 1)
)
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV10R02.setProductRelease("Cisco IOS 10.2")
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV10R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV10R02.setDescription("ds1 capabilities")

ciscoRFC1406CapabilityV122R12T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 102, 2)
)
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12T.setProductRelease("Cisco IOS 12.2(12)T")
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12T.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12T.setDescription("ds1 capabilities")

ciscoRFC1406CapabilityV122R12TRev2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 102, 3)
)
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12TRev2.setProductRelease("Cisco IOS 12.2(12)T")
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12TRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRFC1406CapabilityV122R12TRev2.setDescription("ds1 capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RFC1406-CAPABILITY",
    **{"ciscoRFC1406Capability": ciscoRFC1406Capability,
       "ciscoRFC1406CapabilityV10R02": ciscoRFC1406CapabilityV10R02,
       "ciscoRFC1406CapabilityV122R12T": ciscoRFC1406CapabilityV122R12T,
       "ciscoRFC1406CapabilityV122R12TRev2": ciscoRFC1406CapabilityV122R12TRev2}
)
