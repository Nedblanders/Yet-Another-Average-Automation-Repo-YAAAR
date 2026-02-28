# SNMP MIB module (CISCO-SONET-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SONET-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:58 2026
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

ciscoSonetExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 261)
)
if mibBuilder.loadTexts:
    ciscoSonetExtCapability.setRevisions(
        ("2003-12-23 00:00",
         "2003-03-13 00:00",
         "2002-02-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSonetExtCapability.setLastUpdated("200312230000Z")
if mibBuilder.loadTexts:
    ciscoSonetExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSonetExtCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSonetExtCapability.setDescription("The Agent Capabilities for CISCO-SONET-MIB. - ciscoSonetExtAxsmCapabilityV2R00 is for ATM Switch Service Module(AXSM). - ciscoSonetExtAxsmCapabilityV2R11 is for ATM Switch Service Module(AXSM). - ciscoSonetExtAxsmeCapabilityV21R60 is for Enhanced ATM Switch Service Module(AXSM-E). - ciscoSonetExtCapabilityV5R000 is for Service Resource Module(SRM-E). - ciscoSonetExtSrmeCapabilityV3R00 is for Voice Switch Service Module(VXSM) - ciscoSonetExtSrmeCapabilityV3R00 is for Service Resource Module(SRM-E). - ciscoSonetExtCapabilityV4R00 is for 10 Gig. ATM Switch Service Module(AXSM-XG) and Enhanced ATM Switch Service Module(AXSM-E). - ciscoSonetExtCapabilityV5R000 is for Voice Switch Service Module(VXSM) and MPSM.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSonetExtAxsmCapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 1)
)
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R00.setProductRelease("MGX8850 Release 2.0.00")
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R00.setDescription("CISCO-SONET-MIB Capabilities for ATM Switch Service Module(AXSM).")

ciscoSonetExtAxsmCapabilityV2R11 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 2)
)
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R11.setProductRelease("MGX8850 Release 2.0.11")
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R11.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmCapabilityV2R11.setDescription("CISCO-SONET-MIB Capabilities for ATM Switch Service Module(AXSM).")

ciscoSonetExtAxsmeCapabilityV21R60 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 3)
)
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmeCapabilityV21R60.setProductRelease("MGX8850 Release 2.1.60.")
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmeCapabilityV21R60.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtAxsmeCapabilityV21R60.setDescription("CISCO-SONET-MIB Capabilities for AXSM-E Service Modules.")

ciscoSonetExtSrmeCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 4)
)
if mibBuilder.loadTexts:
    ciscoSonetExtSrmeCapabilityV3R00.setProductRelease("MGX8800 Release 3.0")
if mibBuilder.loadTexts:
    ciscoSonetExtSrmeCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtSrmeCapabilityV3R00.setDescription("CISCO-SONET-MIB Capabilities of Enhanced Service Resource Module(SRM-E).")

ciscoSonetExtCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 5)
)
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV4R00.setProductRelease("MGX8850, MGX8950 Release 4.0.00.")
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV4R00.setDescription("CISCO-SONET-MIB Capabilities for AXSM, AXSM-E, AXSM-XG and PXM1E Modules.")

ciscoSonetExtCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 261, 6)
)
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSonetExtCapabilityV5R00.setDescription("Cisco Sonet Ext MIB capabilities for Voice Switch Service Module(VXSM) and MPSM in release 5.0.0.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SONET-EXT-CAPABILITY",
    **{"ciscoSonetExtCapability": ciscoSonetExtCapability,
       "ciscoSonetExtAxsmCapabilityV2R00": ciscoSonetExtAxsmCapabilityV2R00,
       "ciscoSonetExtAxsmCapabilityV2R11": ciscoSonetExtAxsmCapabilityV2R11,
       "ciscoSonetExtAxsmeCapabilityV21R60": ciscoSonetExtAxsmeCapabilityV21R60,
       "ciscoSonetExtSrmeCapabilityV3R00": ciscoSonetExtSrmeCapabilityV3R00,
       "ciscoSonetExtCapabilityV4R00": ciscoSonetExtCapabilityV4R00,
       "ciscoSonetExtCapabilityV5R00": ciscoSonetExtCapabilityV5R00}
)
