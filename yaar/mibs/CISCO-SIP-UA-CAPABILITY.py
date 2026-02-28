# SNMP MIB module (CISCO-SIP-UA-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SIP-UA-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:28 2026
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

ciscoSipUaCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 172)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapability.setRevisions(
        ("2005-06-22 00:00",
         "2003-07-30 00:00",
         "2003-03-21 00:00",
         "2001-09-26 00:00",
         "2001-06-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapability.setLastUpdated("200506220000Z")
if mibBuilder.loadTexts:
    ciscoSipUaCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSipUaCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sip@cisco.com")
if mibBuilder.loadTexts:
    ciscoSipUaCapability.setDescription("Agent capabilities for the CISCO-SIP-UA-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSipUaCapabilityV12R0202 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 1)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0202.setProductRelease("Cisco IOS 12.2(2).")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0202.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0202.setDescription("IOS 12.2 Cisco SIP User Agent MIB capabilities.")

ciscoSipUaCapabilityV12R0208 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 2)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0208.setProductRelease("Cisco IOS 12.2(8).")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0208.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0208.setDescription("IOS 12.2 Cisco SIP User Agent MIB capabilities.")

ciscoSipUaCapabilityV12R0211 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 3)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0211.setProductRelease("Cisco IOS 12.2(11).")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0211.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0211.setDescription("IOS 12.2 Cisco SIP User Agent MIB capabilities.")

ciscoSipUaCapabilityV12R0215 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 4)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0215.setProductRelease("Cisco IOS 12.2(15).")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0215.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0215.setDescription("IOS 12.2 Cisco SIP User Agent MIB capabilities.")

ciscoSipUaCapabilityV12R0302 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 5)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0302.setProductRelease("Cisco IOS 12.3(2).")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0302.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0302.setDescription("IOS 12.3 Cisco SIP User Agent MIB capabilities.")

ciscoSipUaCapabilityV12R0402T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 172, 6)
)
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0402T.setProductRelease("Cisco IOS 12.4(2)T.")
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0402T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSipUaCapabilityV12R0402T.setDescription("IOS 12.4(2)T Cisco SIP User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SIP-UA-CAPABILITY",
    **{"ciscoSipUaCapability": ciscoSipUaCapability,
       "ciscoSipUaCapabilityV12R0202": ciscoSipUaCapabilityV12R0202,
       "ciscoSipUaCapabilityV12R0208": ciscoSipUaCapabilityV12R0208,
       "ciscoSipUaCapabilityV12R0211": ciscoSipUaCapabilityV12R0211,
       "ciscoSipUaCapabilityV12R0215": ciscoSipUaCapabilityV12R0215,
       "ciscoSipUaCapabilityV12R0302": ciscoSipUaCapabilityV12R0302,
       "ciscoSipUaCapabilityV12R0402T": ciscoSipUaCapabilityV12R0402T}
)
