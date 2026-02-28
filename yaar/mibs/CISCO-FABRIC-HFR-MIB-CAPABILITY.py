# SNMP MIB module (CISCO-FABRIC-HFR-MIB-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRIC-HFR-MIB-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:23 2026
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

ciscoFabricHfrCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 511)
)
if mibBuilder.loadTexts:
    ciscoFabricHfrCapability.setRevisions(
        ("2006-06-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFabricHfrCapability.setLastUpdated("200606120000Z")
if mibBuilder.loadTexts:
    ciscoFabricHfrCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricHfrCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-fabric@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricHfrCapability.setDescription("The capabilities description of CISCO-FABRIC-HFR-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cfhCapabilityIOSXRV3R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 511, 1)
)
if mibBuilder.loadTexts:
    cfhCapabilityIOSXRV3R03.setProductRelease("Cisco IOS XR 3.3 on CRS-1 ")
if mibBuilder.loadTexts:
    cfhCapabilityIOSXRV3R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfhCapabilityIOSXRV3R03.setDescription("CISCO-FABRIC-HFR-MIB capabilities for IOS XR release 3.3")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRIC-HFR-MIB-CAPABILITY",
    **{"ciscoFabricHfrCapability": ciscoFabricHfrCapability,
       "cfhCapabilityIOSXRV3R03": cfhCapabilityIOSXRV3R03}
)
