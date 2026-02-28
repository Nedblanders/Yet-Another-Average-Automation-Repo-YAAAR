# SNMP MIB module (CISCO-EVC-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-EVC-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:05 2026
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

ciscoEvcCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 568)
)
if mibBuilder.loadTexts:
    ciscoEvcCapability.setRevisions(
        ("2008-08-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoEvcCapability.setLastUpdated("200808260000Z")
if mibBuilder.loadTexts:
    ciscoEvcCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEvcCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ethermibs@cisco.com")
if mibBuilder.loadTexts:
    ciscoEvcCapability.setDescription("Agent capabilities for the CISCO-EVC-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoEvcCapabilityV12R02SR = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 568, 1)
)
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02SR.setProductRelease("Cisco IOS 12.2 SR Release")
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02SR.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02SR.setDescription("CISCO-EVC-MIB capabilities.")

ciscoEvcCapabilityV12R02XO = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 568, 2)
)
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02XO.setProductRelease("Cisco IOS 12.2 XO Release.")
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02XO.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEvcCapabilityV12R02XO.setDescription("CISCO-EVC-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-EVC-CAPABILITY",
    **{"ciscoEvcCapability": ciscoEvcCapability,
       "ciscoEvcCapabilityV12R02SR": ciscoEvcCapabilityV12R02SR,
       "ciscoEvcCapabilityV12R02XO": ciscoEvcCapabilityV12R02XO}
)
