# SNMP MIB module (CISCO-ATM-CELL-LAYER-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-CELL-LAYER-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:54 2026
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

ciscoAtmCellLayerCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 275)
)
if mibBuilder.loadTexts:
    ciscoAtmCellLayerCapability.setRevisions(
        ("2003-01-30 00:00",
         "2002-05-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmCellLayerCapability.setLastUpdated("200301300000Z")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerCapability.setDescription("The Agent Capabilities for CISCO-ATM-CELL-LAYER-MIB. - cacLayerCapabilityAxsmV2R00 is for ATM Switch Service Module(AXSM). - cacLayerCapabilityAxsmeV2R0160 is for Enhanced AXSM(AXSM-E). - cacLayerCapabilityAxsmxgV4R00 is for 10 Gig. AXSM(AXSM-XG).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cacLayerCapabilityAxsmV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 275, 1)
)
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmV2R00.setProductRelease("MGX8850 Release 2.0.00")
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmV2R00.setDescription("CISCO-ATM-CELL-LAYER-MIB Capabilities for AXSM Service Module.")

cacLayerCapabilityAxsmeV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 275, 2)
)
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmeV2R0160.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmeV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmeV2R0160.setDescription("CISCO-ATM-CELL-LAYER-MIB Capabilities for Enhanced AXSM(AXSM-E) Service Module.")

cacLayerCapabilityAxsmxgV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 275, 3)
)
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmxgV4R00.setProductRelease("MGX8950 Release 4.0.00")
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmxgV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cacLayerCapabilityAxsmxgV4R00.setDescription("CISCO-ATM-CELL-LAYER-MIB Capabilities for 10 Gig. AXSM Service Module (AXSM-XG).")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-CELL-LAYER-CAPABILITY",
    **{"ciscoAtmCellLayerCapability": ciscoAtmCellLayerCapability,
       "cacLayerCapabilityAxsmV2R00": cacLayerCapabilityAxsmV2R00,
       "cacLayerCapabilityAxsmeV2R0160": cacLayerCapabilityAxsmeV2R0160,
       "cacLayerCapabilityAxsmxgV4R00": cacLayerCapabilityAxsmxgV4R00}
)
