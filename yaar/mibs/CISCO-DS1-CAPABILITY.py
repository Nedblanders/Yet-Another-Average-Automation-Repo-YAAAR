# SNMP MIB module (CISCO-DS1-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS1-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:29 2026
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

ciscoDs1Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 273)
)
if mibBuilder.loadTexts:
    ciscoDs1Capability.setRevisions(
        ("2007-10-31 00:00",
         "2007-09-10 00:00",
         "2007-05-11 00:00",
         "2006-06-16 00:00",
         "2005-07-11 00:00",
         "2003-12-22 00:00",
         "2002-04-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDs1Capability.setLastUpdated("200710310000Z")
if mibBuilder.loadTexts:
    ciscoDs1Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDs1Capability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs1Capability.setDescription("The agent capabilities for DS1-MIB for Cisco Products Series. - ciscoDs1AxsmeCapabilityV3R00 is for Enhanced ATM Switch Service Module(AXSM-E), and Enhanced Processor Switch Module 1(PXM1E) uplink. - ciscoDs1CapabilityV5R00 is for Voice Switch Service Module(VXSM) and MPSM Module Release 5.0.0.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoDs1AxsmeCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 1)
)
if mibBuilder.loadTexts:
    ciscoDs1AxsmeCapabilityV3R00.setProductRelease("MGX8850 Release 3.0")
if mibBuilder.loadTexts:
    ciscoDs1AxsmeCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1AxsmeCapabilityV3R00.setDescription("DS1-MIB Capabilities.")

ciscoDs1CapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 2)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R00.setDescription("DS1 MIB capabilities for VXSM and MPSM in release 5.0.0")

ciscoDs1CapabilityV5R100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 3)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R100.setProductRelease("MGX8880 Release 5.1.0")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R100.setDescription("DS1 MIB capabilities for VXSM and MPSM in release 5.1.0")

ciscoDs1CapabilityV5R310 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 4)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R310.setProductRelease("MGX8880 Release 5.3.1")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R310.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R310.setDescription("DS1 MIB capabilities for VXSM in release 5.3.1")

ciscoDs1CapabilityMARsV12R5T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 6)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityMARsV12R5T.setProductRelease("IOS 12.5T for Cisco Access Routers and ISRs")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityMARsV12R5T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityMARsV12R5T.setDescription("Agent capabilities for Cisco 3700 series routers, IAD2430 and 2800, 3800 Series Integrated Services Routers.")

ciscoDs1CapabilityAS5xxxV12R5T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 7)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityAS5xxxV12R5T.setProductRelease("IOS 12.5T for Cisco Access Servers")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityAS5xxxV12R5T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityAS5xxxV12R5T.setDescription("Agent capabilities for Cisco AS5xxx routers.")

ciscoDs1CapabilityV5R500 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 273, 8)
)
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R500.setProductRelease("MGX8880 Release 5.5.0")
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R500.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs1CapabilityV5R500.setDescription("DS1 MIB capabilities for VXSM in release 5.5.0.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS1-CAPABILITY",
    **{"ciscoDs1Capability": ciscoDs1Capability,
       "ciscoDs1AxsmeCapabilityV3R00": ciscoDs1AxsmeCapabilityV3R00,
       "ciscoDs1CapabilityV5R00": ciscoDs1CapabilityV5R00,
       "ciscoDs1CapabilityV5R100": ciscoDs1CapabilityV5R100,
       "ciscoDs1CapabilityV5R310": ciscoDs1CapabilityV5R310,
       "ciscoDs1CapabilityMARsV12R5T": ciscoDs1CapabilityMARsV12R5T,
       "ciscoDs1CapabilityAS5xxxV12R5T": ciscoDs1CapabilityAS5xxxV12R5T,
       "ciscoDs1CapabilityV5R500": ciscoDs1CapabilityV5R500}
)
