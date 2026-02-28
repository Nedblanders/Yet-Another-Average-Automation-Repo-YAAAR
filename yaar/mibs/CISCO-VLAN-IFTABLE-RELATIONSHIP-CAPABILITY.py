# SNMP MIB module (CISCO-VLAN-IFTABLE-RELATIONSHIP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-IFTABLE-RELATIONSHIP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:14 2026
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

ciscoVlanIfTableRelCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 369)
)
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapability.setRevisions(
        ("2013-08-08 00:00",
         "2006-01-18 00:00",
         "2004-02-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapability.setLastUpdated("201308080000Z")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapability.setDescription("The agent capabilities description of CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoVlanIfTableRelCapV12R0119E = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 369, 1)
)
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapV12R0119E.setProductRelease("""\
Cisco IOS 12.1(19E) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapV12R0119E.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapV12R0119E.setDescription("CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB agent capabilities.")

ciscoVlanIfTableRelCapIOSXRV3R2CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 369, 2)
)
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapIOSXRV3R2CRS1.setProductRelease("Cisco IOS XR 3.2.0 for CRS-1")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapIOSXRV3R2CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapIOSXRV3R2CRS1.setDescription("CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB capabilities for IOS XR release 3.2.0")

ciscoVlanIfTableRelCapNxOSV6R0202PN7K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 369, 3)
)
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapNxOSV6R0202PN7K.setProductRelease("""\
Cisco NX-OS 6.2(2) on Nexus 7000
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapNxOSV6R0202PN7K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelCapNxOSV6R0202PN7K.setDescription("CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB agent capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-IFTABLE-RELATIONSHIP-CAPABILITY",
    **{"ciscoVlanIfTableRelCapability": ciscoVlanIfTableRelCapability,
       "ciscoVlanIfTableRelCapV12R0119E": ciscoVlanIfTableRelCapV12R0119E,
       "ciscoVlanIfTableRelCapIOSXRV3R2CRS1": ciscoVlanIfTableRelCapIOSXRV3R2CRS1,
       "ciscoVlanIfTableRelCapNxOSV6R0202PN7K": ciscoVlanIfTableRelCapNxOSV6R0202PN7K}
)
