# SNMP MIB module (CISCO-SONET-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SONET-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:55 2026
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

ciscoSonetCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 266)
)
if mibBuilder.loadTexts:
    ciscoSonetCapability.setRevisions(
        ("2004-02-19 00:00",
         "2003-03-11 00:00",
         "2002-03-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSonetCapability.setLastUpdated("200402190000Z")
if mibBuilder.loadTexts:
    ciscoSonetCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSonetCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSonetCapability.setDescription("Agent capabilities for SONET-MIB(RFC 2558). ciscoSonetCapabilityAxsmV2R01 for AXSM module. ciscoSonetCapabilitySrmeV3R00 for SRME module. ciscoSonetCapabilityAxsmxgV4R00 for AXSM-XG module. ciscoSonetCapabilityV5R00 for VXSM, SRME and MPSM module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSonetCapabilityAxsmV2R0100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 266, 1)
)
if mibBuilder.loadTexts:
    ciscoSonetCapabilityAxsmV2R0100.setProductRelease("MGX8850 Release 2.1.00")
if mibBuilder.loadTexts:
    ciscoSonetCapabilityAxsmV2R0100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetCapabilityAxsmV2R0100.setDescription("Sonet MIB Capabilities for Following Service Modules: ATM Switch Service Module(AXSM) AXSM Enhanced(AXSM-E).")

ciscoSonetCapabilitySrmeV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 266, 2)
)
if mibBuilder.loadTexts:
    ciscoSonetCapabilitySrmeV3R00.setProductRelease("MGX8850 Release 3.00")
if mibBuilder.loadTexts:
    ciscoSonetCapabilitySrmeV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetCapabilitySrmeV3R00.setDescription("Sonet MIB Capabilities for Service Resource Module Enhanced(SRME) module.")

ciscoSonetCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 266, 3)
)
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV4R00.setProductRelease("MGX8950  and MGX8850 Release 4.0.00")
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV4R00.setDescription("Sonet MIB Capabilities for Service Module: 10 Gig. ATM Switch Service Module(AXSM-XG), AXSM Service Module Enhanced(AXSM-E) and Processor Switch Module Enhanced(PXM1E) controller card.")

ciscoSonetCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 266, 4)
)
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetCapabilityV5R00.setDescription("Sonet MIB capabilities for Voice Switch Service Module(VXSM), SRME and MPSM in release 5.0.0")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SONET-CAPABILITY",
    **{"ciscoSonetCapability": ciscoSonetCapability,
       "ciscoSonetCapabilityAxsmV2R0100": ciscoSonetCapabilityAxsmV2R0100,
       "ciscoSonetCapabilitySrmeV3R00": ciscoSonetCapabilitySrmeV3R00,
       "ciscoSonetCapabilityV4R00": ciscoSonetCapabilityV4R00,
       "ciscoSonetCapabilityV5R00": ciscoSonetCapabilityV5R00}
)
