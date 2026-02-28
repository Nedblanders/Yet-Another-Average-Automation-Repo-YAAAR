# SNMP MIB module (CISCO-MGX8800-IF-MAPPING-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX8800-IF-MAPPING-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:00 2026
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

ciscoMgx8800IfMappingCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 278)
)
if mibBuilder.loadTexts:
    ciscoMgx8800IfMappingCapability.setRevisions(
        ("2002-08-01 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx8800IfMappingCapability.setLastUpdated("200208010000Z")
if mibBuilder.loadTexts:
    ciscoMgx8800IfMappingCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx8800IfMappingCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx8800IfMappingCapability.setDescription("The Agent Capabilities for CISCO-MGX8800-IF-MAPPING-MIB. - The cmiMappingCapabilityMgxV3R00 is for MGX8850 Release 3.0.00. - The cmiMappingCapabilityRpmxfV12R02 is for RPM-XF module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cmiMappingCapabilityMgxV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 278, 1)
)
if mibBuilder.loadTexts:
    cmiMappingCapabilityMgxV3R00.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    cmiMappingCapabilityMgxV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmiMappingCapabilityMgxV3R00.setDescription("Agent capabilities for MGX8850.")

cmiMappingCapabilityRpmxfV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 278, 2)
)
if mibBuilder.loadTexts:
    cmiMappingCapabilityRpmxfV12R02.setProductRelease("IOS Release 12.2(8)T2.")
if mibBuilder.loadTexts:
    cmiMappingCapabilityRpmxfV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmiMappingCapabilityRpmxfV12R02.setDescription("Agent capabilities for RPM-XF module.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX8800-IF-MAPPING-CAPABILITY",
    **{"ciscoMgx8800IfMappingCapability": ciscoMgx8800IfMappingCapability,
       "cmiMappingCapabilityMgxV3R00": cmiMappingCapabilityMgxV3R00,
       "cmiMappingCapabilityRpmxfV12R02": cmiMappingCapabilityRpmxfV12R02}
)
