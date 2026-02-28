# SNMP MIB module (CISCO-IP-RAN-BACKHAUL-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-RAN-BACKHAUL-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:04 2026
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

ciscoIpRanBhCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 461)
)
if mibBuilder.loadTexts:
    ciscoIpRanBhCapability.setRevisions(
        ("2010-07-14 00:00",
         "2005-09-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpRanBhCapability.setLastUpdated("201007140000Z")
if mibBuilder.loadTexts:
    ciscoIpRanBhCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpRanBhCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ran-o@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpRanBhCapability.setDescription("Agent capabilities for the CISCO-IP-RAN-BACKHAUL-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoIpRanBhCapabilityV12R0402MR = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 461, 1)
)
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0402MR.setProductRelease("Cisco IOS 12.4(2)MR1.")
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0402MR.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0402MR.setDescription("IOS 12.4(2)MR1 Cisco CISCO-IP-RAN-BACKHAUL-MIB User Agent MIB capabilities.")

ciscoIpRanBhCapabilityV12R0412MR1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 461, 2)
)
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0412MR1.setProductRelease("Cisco IOS 12.4(12)MR1.")
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0412MR1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBhCapabilityV12R0412MR1.setDescription("IOS 12.4(12)MR1 Cisco CISCO-IP-RAN-BACKHAUL-MIB User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-RAN-BACKHAUL-CAPABILITY",
    **{"ciscoIpRanBhCapability": ciscoIpRanBhCapability,
       "ciscoIpRanBhCapabilityV12R0402MR": ciscoIpRanBhCapabilityV12R0402MR,
       "ciscoIpRanBhCapabilityV12R0412MR1": ciscoIpRanBhCapabilityV12R0412MR1}
)
