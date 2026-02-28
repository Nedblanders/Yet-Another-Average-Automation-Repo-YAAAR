# SNMP MIB module (CISCO-SSG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SSG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:19 2026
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

ciscoSsgCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 1500)
)
if mibBuilder.loadTexts:
    ciscoSsgCapability.setRevisions(
        ("2004-08-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSsgCapability.setLastUpdated("200408130000Z")
if mibBuilder.loadTexts:
    ciscoSsgCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSsgCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ssg@cisco.com")
if mibBuilder.loadTexts:
    ciscoSsgCapability.setDescription("This is the Agent Capability MIB for CISCO-SSG-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSsgCapabilityV12R03RevT = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 1500, 1)
)
if mibBuilder.loadTexts:
    ciscoSsgCapabilityV12R03RevT.setProductRelease("Cisco IOS 12.3T")
if mibBuilder.loadTexts:
    ciscoSsgCapabilityV12R03RevT.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSsgCapabilityV12R03RevT.setDescription("CISCO-SSG-MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SSG-CAPABILITY",
    **{"ciscoSsgCapability": ciscoSsgCapability,
       "ciscoSsgCapabilityV12R03RevT": ciscoSsgCapabilityV12R03RevT}
)
