# SNMP MIB module (CISCO-CONTEXT-MAPPING-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTEXT-MAPPING-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:04 2026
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

ciscoContextMappingCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 564)
)
if mibBuilder.loadTexts:
    ciscoContextMappingCapability.setRevisions(
        ("2008-08-22 00:00",
         "2008-03-24 00:00",
         "2005-05-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoContextMappingCapability.setLastUpdated("200808220000Z")
if mibBuilder.loadTexts:
    ciscoContextMappingCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoContextMappingCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoContextMappingCapability.setDescription("Agent capabilities for the CISCO-CONTEXT-MAPPING-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoContextMappingCapV12R02S = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 564, 1)
)
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02S.setProductRelease("Cisco IOS 12.2S")
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02S.setDescription("CISCO-CONTEXT-MAPPING-MIB capabilities.")

ciscoContextMappingCapV12R02SG = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 564, 2)
)
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02SG.setProductRelease("Cisco IOS 12.2SG")
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02SG.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContextMappingCapV12R02SG.setDescription("CISCO-CONTEXT-MAPPING-MIB capabilities.")

ciscoContextMappingIOSXRV3R7FCICRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 564, 3)
)
if mibBuilder.loadTexts:
    ciscoContextMappingIOSXRV3R7FCICRS1.setProductRelease("Cisco IOS XR 3.7FCI for CRS-1")
if mibBuilder.loadTexts:
    ciscoContextMappingIOSXRV3R7FCICRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContextMappingIOSXRV3R7FCICRS1.setDescription("CISCO-CONTEXT-MAPPING-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTEXT-MAPPING-CAPABILITY",
    **{"ciscoContextMappingCapability": ciscoContextMappingCapability,
       "ciscoContextMappingCapV12R02S": ciscoContextMappingCapV12R02S,
       "ciscoContextMappingCapV12R02SG": ciscoContextMappingCapV12R02SG,
       "ciscoContextMappingIOSXRV3R7FCICRS1": ciscoContextMappingIOSXRV3R7FCICRS1}
)
