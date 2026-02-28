# SNMP MIB module (CISCO-ATM-VIRTUAL-IF-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-VIRTUAL-IF-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:45 2026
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

ciscoAtmVirtualIfCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 279)
)
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfCapability.setRevisions(
        ("2005-11-14 00:00",
         "2003-09-10 00:00",
         "2003-03-24 00:00",
         "2002-05-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfCapability.setLastUpdated("200511140000Z")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmVirtualIfCapability.setDescription("The Agent Capabilities for CISCO-ATM-VIRTUAL-IF-MIB. - cavIfCapmVirtualIfCapabilityV2R00 is for AXSM module in Release 2.0. - cavIfCapabilityAxsmV2R0010 is for AXSM Service Module in Release 2.0.10. - cavIfCapabilityAxsmeV2R0160 is for AXSM-E Service Module in Release 2.1.60.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cavIfCapabilityAxsmV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 279, 1)
)
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R00.setProductRelease("MGX8850 Release 2.00")
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R00.setDescription("CISCO-ATM-VIRTUAL-IF-MIB Capabilities for AXSM Service Module.")

cavIfCapabilityAxsmV2R0010 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 279, 2)
)
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R0010.setProductRelease("MGX8850 Release 2.0.10")
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R0010.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmV2R0010.setDescription("CISCO-ATM-VIRTUAL-IF-MIB Capabilities for AXSM Service Module.")

cavIfCapabilityAxsmeV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 279, 3)
)
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmeV2R0160.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmeV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cavIfCapabilityAxsmeV2R0160.setDescription("CISCO-ATM-VIRTUAL-IF-MIB Capabilities for Enhanced AXSM (AXSM-E)module.")

cavIfCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 279, 4)
)
if mibBuilder.loadTexts:
    cavIfCapabilityV4R00.setProductRelease("MGX8950, MGX8850 Release 4.00.00")
if mibBuilder.loadTexts:
    cavIfCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cavIfCapabilityV4R00.setDescription("CISCO-ATM-VIRTUAL-IF-MIB Capabilities for 10 Gig. AXSM module (AXSM-XG), Enhanced AXSM module (AXSM-E) and Processor Switch Module Enhanced(PXM1E) controller card.")

cavIfCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 279, 5)
)
if mibBuilder.loadTexts:
    cavIfCapabilityV5R00.setProductRelease("MGX8950, MGX8850 Release 5.00.00")
if mibBuilder.loadTexts:
    cavIfCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cavIfCapabilityV5R00.setDescription("CISCO-ATM-VIRTUAL-IF-MIB Capabilities for MPSM155 service module.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-VIRTUAL-IF-CAPABILITY",
    **{"ciscoAtmVirtualIfCapability": ciscoAtmVirtualIfCapability,
       "cavIfCapabilityAxsmV2R00": cavIfCapabilityAxsmV2R00,
       "cavIfCapabilityAxsmV2R0010": cavIfCapabilityAxsmV2R0010,
       "cavIfCapabilityAxsmeV2R0160": cavIfCapabilityAxsmeV2R0160,
       "cavIfCapabilityV4R00": cavIfCapabilityV4R00,
       "cavIfCapabilityV5R00": cavIfCapabilityV5R00}
)
