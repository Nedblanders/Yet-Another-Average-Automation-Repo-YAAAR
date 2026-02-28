# SNMP MIB module (CISCO-ITP-GSP2-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GSP2-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:04 2026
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

ciscoGsp2Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 307)
)
if mibBuilder.loadTexts:
    ciscoGsp2Capability.setRevisions(
        ("2004-08-25 00:00",
         "2003-11-24 00:00",
         "2003-07-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGsp2Capability.setLastUpdated("200408250000Z")
if mibBuilder.loadTexts:
    ciscoGsp2Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGsp2Capability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoGsp2Capability.setDescription("Agent capabilities for the CISCO-ITP-GSP2-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoGsp2CapabilityV12R0204MB4 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 307, 1)
)
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R0204MB4.setProductRelease("Cisco IOS 12.2(4)MB10")
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R0204MB4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R0204MB4.setDescription("IOS 12.2(4)MB10 Cisco CISCO-ITP-GSP2-MIB.my User Agent MIB capabilities.")

ciscoGsp2CapabilityV12R022004SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 307, 2)
)
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022004SW.setProductRelease("Cisco IOS 12.2(20.4)SW")
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022004SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022004SW.setDescription("IOS 12.2(20.4)SW Cisco CISCO-ITP-GSP2-MIB.my User Agent MIB capabilities.")

ciscoGsp2CapabilityV12R022300SW1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 307, 3)
)
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022300SW1.setProductRelease("Cisco IOS 12.2(23)SW1")
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022300SW1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsp2CapabilityV12R022300SW1.setDescription("IOS 12.2(23)SW1 Cisco CISCO-ITP-GSP2-MIB.my User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GSP2-CAPABILITY",
    **{"ciscoGsp2Capability": ciscoGsp2Capability,
       "ciscoGsp2CapabilityV12R0204MB4": ciscoGsp2CapabilityV12R0204MB4,
       "ciscoGsp2CapabilityV12R022004SW": ciscoGsp2CapabilityV12R022004SW,
       "ciscoGsp2CapabilityV12R022300SW1": ciscoGsp2CapabilityV12R022300SW1}
)
