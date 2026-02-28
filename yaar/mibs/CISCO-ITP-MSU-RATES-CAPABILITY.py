# SNMP MIB module (CISCO-ITP-MSU-RATES-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-MSU-RATES-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:30 2026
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

ciscoItpMsuRatesCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 537)
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesCapability.setRevisions(
        ("2007-03-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRatesCapability.setLastUpdated("200703200000Z")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-itp@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesCapability.setDescription("Agent capabilities for the CISCO-ITP-MSU-RATES-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoItpMsuCapabilityV12R0225SW7 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 537, 1)
)
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0225SW7.setProductRelease("Cisco IOS 12.2(25)SW7")
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0225SW7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0225SW7.setDescription("Cisco IOS 12.2(25)SW7 CISCO-ITP-MSU-RATES-MIB.my User Agent MIB capabilities.")

ciscoItpMsuCapabilityV12R0218IXB = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 537, 2)
)
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0218IXB.setProductRelease("Cisco IOS 12.2(18)IXB")
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0218IXB.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0218IXB.setDescription("Cisco IOS 12.2(18)IXB CISCO-ITP-MSU-RATES-MIB.my User Agent MIB capabilities.")

ciscoItpMsuCapabilityV12R0411SW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 537, 3)
)
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0411SW.setProductRelease("Cisco IOS 12.4(11)SW")
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0411SW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuCapabilityV12R0411SW.setDescription("Cisco IOS 12.4(11)SW CISCO-ITP-MSU-RATES-MIB.my User Agent MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-MSU-RATES-CAPABILITY",
    **{"ciscoItpMsuRatesCapability": ciscoItpMsuRatesCapability,
       "ciscoItpMsuCapabilityV12R0225SW7": ciscoItpMsuCapabilityV12R0225SW7,
       "ciscoItpMsuCapabilityV12R0218IXB": ciscoItpMsuCapabilityV12R0218IXB,
       "ciscoItpMsuCapabilityV12R0411SW": ciscoItpMsuCapabilityV12R0411SW}
)
