# SNMP MIB module (CISCO-IETF-SCTP-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-SCTP-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:13 2026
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

ciscoSctpExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 220)
)
if mibBuilder.loadTexts:
    ciscoSctpExtCapability.setRevisions(
        ("2002-01-21 00:00",
         "2001-11-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSctpExtCapability.setLastUpdated("200201210000Z")
if mibBuilder.loadTexts:
    ciscoSctpExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSctpExtCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sctp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSctpExtCapability.setDescription("Agent capabilities for the CISCO-IETF-SCTP-EXT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSctpExtCapabilityV12R024MB1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 220, 1)
)
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R024MB1.setProductRelease("Cisco IOS 12.2(4)MB1")
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R024MB1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R024MB1.setDescription("IOS 12.2(4)MB1 Cisco CISCO-IETF-SCTP-EXT-MIB.my User Agent MIB capabilities.")

ciscoSctpExtCapabilityV12R0204MB3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 220, 2)
)
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R0204MB3.setProductRelease("Cisco IOS 12.2(4)MB3")
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R0204MB3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSctpExtCapabilityV12R0204MB3.setDescription("IOS 12.2(4)MB3 Cisco CISCO-IETF-SCTP-EXT-MIB.my User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-SCTP-EXT-CAPABILITY",
    **{"ciscoSctpExtCapability": ciscoSctpExtCapability,
       "ciscoSctpExtCapabilityV12R024MB1": ciscoSctpExtCapabilityV12R024MB1,
       "ciscoSctpExtCapabilityV12R0204MB3": ciscoSctpExtCapabilityV12R0204MB3}
)
