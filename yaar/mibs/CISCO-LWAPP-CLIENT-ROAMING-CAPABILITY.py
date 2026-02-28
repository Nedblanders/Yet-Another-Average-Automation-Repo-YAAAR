# SNMP MIB module (CISCO-LWAPP-CLIENT-ROAMING-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-CLIENT-ROAMING-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:43 2026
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
 TextualConvention,
 TimeInterval) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval")


# MODULE-IDENTITY

ciscoLwappClientRoamingCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 501)
)
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapability.setRevisions(
        ("2010-02-06 00:00",
         "2006-05-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapability.setLastUpdated("201002060000Z")
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapability.setDescription("Agent capabilities for CISCO-LWAPP-CLIENT-ROAMING-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoLwappClientRoamingCapabilityCUWNSV4R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 501, 1)
)
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV4R0.setProductRelease("""\
Cisco Unified Wireless Network Software
                        Release 4.0.""")
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV4R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV4R0.setDescription("CISCO-LWAPP-CLIENT-ROAMING-MIB capabilities.")

ciscoLwappClientRoamingCapabilityCUWNSV7R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 501, 2)
)
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV7R0.setProductRelease("""\
Cisco Unified Wireless Network Software
                        Release 7.0.""")
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV7R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappClientRoamingCapabilityCUWNSV7R0.setDescription("CISCO-LWAPP-CLIENT-ROAMING-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-CLIENT-ROAMING-CAPABILITY",
    **{"ciscoLwappClientRoamingCapability": ciscoLwappClientRoamingCapability,
       "ciscoLwappClientRoamingCapabilityCUWNSV4R0": ciscoLwappClientRoamingCapabilityCUWNSV4R0,
       "ciscoLwappClientRoamingCapabilityCUWNSV7R0": ciscoLwappClientRoamingCapabilityCUWNSV7R0}
)
