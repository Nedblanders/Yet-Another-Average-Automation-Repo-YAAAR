# SNMP MIB module (CISCO-DS3-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS3-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:34 2026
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

ciscoDs3Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 265)
)
if mibBuilder.loadTexts:
    ciscoDs3Capability.setRevisions(
        ("2004-05-06 00:00",
         "2003-12-22 00:00",
         "2003-03-12 00:00",
         "2002-05-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDs3Capability.setLastUpdated("200405060000Z")
if mibBuilder.loadTexts:
    ciscoDs3Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDs3Capability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs3Capability.setDescription("The Agent Capabilities for DS3-MIB(RFC 2496).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoDs3CapabilityV2R0100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 265, 1)
)
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV2R0100.setProductRelease("MGX8850 Release 2.1.00")
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV2R0100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV2R0100.setDescription("DS3 MIB Capabilities for Following Modules: ATM Switch Service Module(AXSM). AXSM-E(AXSM Enhanced).")

ciscoDs3CapabilitySrmV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 265, 2)
)
if mibBuilder.loadTexts:
    ciscoDs3CapabilitySrmV3R00.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    ciscoDs3CapabilitySrmV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3CapabilitySrmV3R00.setDescription("DS3 MIB Capabilities for Service Resource Module(SRM).")

ciscoDs3CapabilityPxm1eV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 265, 3)
)
if mibBuilder.loadTexts:
    ciscoDs3CapabilityPxm1eV3R00.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    ciscoDs3CapabilityPxm1eV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3CapabilityPxm1eV3R00.setDescription("DS3 MIB Capabilities for Processor Switch Module Enhanced (PXM1E) controller card.")

ciscoDs3CapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 265, 4)
)
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV4R00.setProductRelease("MGX8950 and MGX8850 Release 4.0.00")
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV4R00.setDescription("DS3 MIB Capabilities for Modules: 10 Gig. ATM Switch Service Module(AXSM-XG), AXSM Service Module Enhanced(AXSM-E) and Processor Switch Module Enhanced(PXM1E) controller card.")

ciscoDs3CapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 265, 5)
)
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs3CapabilityV5R00.setDescription("DS3 MIB capabilities for Voice Switch Service Module(VXSM) and MPSM in release 5.0.0")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS3-CAPABILITY",
    **{"ciscoDs3Capability": ciscoDs3Capability,
       "ciscoDs3CapabilityV2R0100": ciscoDs3CapabilityV2R0100,
       "ciscoDs3CapabilitySrmV3R00": ciscoDs3CapabilitySrmV3R00,
       "ciscoDs3CapabilityPxm1eV3R00": ciscoDs3CapabilityPxm1eV3R00,
       "ciscoDs3CapabilityV4R00": ciscoDs3CapabilityV4R00,
       "ciscoDs3CapabilityV5R00": ciscoDs3CapabilityV5R00}
)
