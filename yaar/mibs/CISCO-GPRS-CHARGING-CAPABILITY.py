# SNMP MIB module (CISCO-GPRS-CHARGING-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-CHARGING-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:55 2026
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

ciscoGprschargingCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 297)
)
if mibBuilder.loadTexts:
    ciscoGprschargingCapability.setRevisions(
        ("2004-02-03 22:30",
         "2003-04-08 17:30")
    )
if mibBuilder.loadTexts:
    ciscoGprschargingCapability.setLastUpdated("200402032230Z")
if mibBuilder.loadTexts:
    ciscoGprschargingCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGprschargingCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGprschargingCapability.setDescription("Agent capabilities for CISCO-GPRS-CHARGING-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cGprschargingCapabilityV12R2M8YD = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 297, 1)
)
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YD.setProductRelease("Cisco IOS 12.2(4)MX & 12.2(8)YD")
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YD.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YD.setDescription("Cisco GPRS CHARGING MIB capabilities.")

cGprschargingCapabilityV12R2M8YY1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 297, 2)
)
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YY1.setProductRelease("Cisco IOS 12.2(8)YY1")
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YY1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YY1.setDescription("Cisco GPRS CHARGING MIB capabilities.")

cGprschargingCapabilityV12R2M8YW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 297, 3)
)
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YW.setProductRelease("Cisco IOS 12.2(8)YW")
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R2M8YW.setDescription("Cisco GPRS CHARGING MIB capabilities.")

cGprschargingCapabilityV12R3M2XB1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 297, 4)
)
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R3M2XB1.setProductRelease("Cisco IOS 12.3(2)XB1")
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R3M2XB1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGprschargingCapabilityV12R3M2XB1.setDescription("Cisco GPRS CHARGING MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-CHARGING-CAPABILITY",
    **{"ciscoGprschargingCapability": ciscoGprschargingCapability,
       "cGprschargingCapabilityV12R2M8YD": cGprschargingCapabilityV12R2M8YD,
       "cGprschargingCapabilityV12R2M8YY1": cGprschargingCapabilityV12R2M8YY1,
       "cGprschargingCapabilityV12R2M8YW": cGprschargingCapabilityV12R2M8YW,
       "cGprschargingCapabilityV12R3M2XB1": cGprschargingCapabilityV12R3M2XB1}
)
