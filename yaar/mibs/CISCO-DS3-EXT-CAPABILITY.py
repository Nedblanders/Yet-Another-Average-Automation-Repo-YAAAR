# SNMP MIB module (CISCO-DS3-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS3-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:35 2026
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

ciscoDs3ExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 262)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtCapability.setRevisions(
        ("2003-12-23 00:00",
         "2003-03-20 00:00",
         "2002-03-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtCapability.setLastUpdated("200312230000Z")
if mibBuilder.loadTexts:
    ciscoDs3ExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDs3ExtCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs3ExtCapability.setDescription("The Agent Capabilities for CISCO-DS3-MIB. - The ciscoDs3ExtAxsmCapabilityV2R00 is for ATM Switch Service Module(AXSM). - The ciscoDs3ExtAxsmeCapabilityV21R60 is for Enhanced AXSM(AXSM-E) Module. - The ciscoDs3ExtSrmCapabilityV3R00 is for Service Resource Module(SRM). - The ciscoDs3ExtFrsm12CapabilityV3R00 is for Frame Relay Service Module(FRSM-12). - The ciscoDs3ExtAxsmxgCapabilityV4R00 is for 10 Gig. AXSM Module (AXSM-XG). - The ciscoDs3ExtCapabilityV5R00 is for Voice Switch Service (VXSM) and MPSM Modules.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoDs3ExtAxsmCapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 1)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmCapabilityV2R00.setProductRelease("MGX8850 Release 2.0")
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmCapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmCapabilityV2R00.setDescription("CISCO-DS3-MIB Capabilities for ATM Switch Service Module(AXSM).")

ciscoDs3ExtAxsmeCapabilityV21R60 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 2)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmeCapabilityV21R60.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmeCapabilityV21R60.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtAxsmeCapabilityV21R60.setDescription("CISCO-DS3-MIB Capabilities for Enhanced AXSM Module(AXSM-E).")

ciscoDs3ExtSrmCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 3)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtSrmCapabilityV3R00.setProductRelease("MGX8850 Release 3.0.00.")
if mibBuilder.loadTexts:
    ciscoDs3ExtSrmCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtSrmCapabilityV3R00.setDescription("CISCO-DS3-MIB Capabilities for Service Resource Module(SRM).")

ciscoDs3ExtFrsm12CapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 4)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtFrsm12CapabilityV3R00.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    ciscoDs3ExtFrsm12CapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtFrsm12CapabilityV3R00.setDescription("CISCO-DS3-MIB Capabilities for Frame Relay Service Module(FRSM-12).")

ciscoDs3ExtCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 5)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV4R00.setProductRelease("""\
MGX8950 and MGX8850 Release 
                         4.0.00""")
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV4R00.setDescription("CISCO-DS3-MIB Capabilities for 10 Gig. AXSM Module(AXSM-XG) and Processor Switch Module Enhanced- (PXM1E) controller card.")

ciscoDs3ExtCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 262, 6)
)
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV5R00.setProductRelease("MGX8850 Release 5.0")
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3ExtCapabilityV5R00.setDescription("CISCO-DS3-MIB capabilities Voice Switch Service Module(VXSM) and MPSM in release 5.0.0")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS3-EXT-CAPABILITY",
    **{"ciscoDs3ExtCapability": ciscoDs3ExtCapability,
       "ciscoDs3ExtAxsmCapabilityV2R00": ciscoDs3ExtAxsmCapabilityV2R00,
       "ciscoDs3ExtAxsmeCapabilityV21R60": ciscoDs3ExtAxsmeCapabilityV21R60,
       "ciscoDs3ExtSrmCapabilityV3R00": ciscoDs3ExtSrmCapabilityV3R00,
       "ciscoDs3ExtFrsm12CapabilityV3R00": ciscoDs3ExtFrsm12CapabilityV3R00,
       "ciscoDs3ExtCapabilityV4R00": ciscoDs3ExtCapabilityV4R00,
       "ciscoDs3ExtCapabilityV5R00": ciscoDs3ExtCapabilityV5R00}
)
