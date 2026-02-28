# SNMP MIB module (CISCO-WAN-ATM-CONN-STAT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-CONN-STAT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:11 2026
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

ciscoWanAtmConnStatCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 9999)
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnStatCapability.setRevisions(
        ("2003-04-08 00:00",
         "2001-03-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnStatCapability.setLastUpdated("200304080000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmConnStatCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmConnStatCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAtmConnStatCapability.setDescription("The Agent Capabilities for CISCO-WAN-ATM-CONN-STAT-MIB for different Service Modules in in MGX8850 Series. - The cwaConnStatCapabilityAxsmV21R60 is for ATM Switch Service Module(AXSM). - The cwAtmConnStatCapabilityAxsmeV2R0170 is for Enhanced AXSM(AXSM-E) module. - The cwAtmConnStatCapabilityPxm1eV2R300 is for PXM1-E module")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cwaConnStatCapabilityAxsmV21R60 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 9999, 1)
)
if mibBuilder.loadTexts:
    cwaConnStatCapabilityAxsmV21R60.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cwaConnStatCapabilityAxsmV21R60.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwaConnStatCapabilityAxsmV21R60.setDescription("CISCO-WAN-ATM-CONN-STAT-MIB capabilities for ATM Switch Service Module(AXSM).")

cwAtmConnStatCapabilityAxsmeV2R0170 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 9999, 2)
)
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityAxsmeV2R0170.setProductRelease("MGX8850 Release 2.1.70")
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityAxsmeV2R0170.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityAxsmeV2R0170.setDescription("CISCO-WAN-ATM-CONN-STAT-MIB capabilities for Enhanced AXSM(AXSM-E) Module.")

cwAtmConnStatCapabilityPxm1eV2R300 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 9999, 3)
)
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityPxm1eV2R300.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityPxm1eV2R300.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnStatCapabilityPxm1eV2R300.setDescription("CISCO-WAN-ATM-CONN-STAT-MIB capabilities for PXM1-E Module.")

cwacsCapabilityAxsmxgV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 9999, 4)
)
if mibBuilder.loadTexts:
    cwacsCapabilityAxsmxgV4R00.setProductRelease("MGX8950 Release 4.0.00")
if mibBuilder.loadTexts:
    cwacsCapabilityAxsmxgV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwacsCapabilityAxsmxgV4R00.setDescription("CISCO-WAN-ATM-CONN-STAT-MIB capabilities for 10 Gig. AXSM Module (AXSM-XG).")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-CONN-STAT-CAPABILITY",
    **{"ciscoWanAtmConnStatCapability": ciscoWanAtmConnStatCapability,
       "cwaConnStatCapabilityAxsmV21R60": cwaConnStatCapabilityAxsmV21R60,
       "cwAtmConnStatCapabilityAxsmeV2R0170": cwAtmConnStatCapabilityAxsmeV2R0170,
       "cwAtmConnStatCapabilityPxm1eV2R300": cwAtmConnStatCapabilityPxm1eV2R300,
       "cwacsCapabilityAxsmxgV4R00": cwacsCapabilityAxsmxgV4R00}
)
