# SNMP MIB module (CISCO-Q-BRIDGE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-Q-BRIDGE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:58:52 2026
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

ciscoQBridgeCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 389)
)
if mibBuilder.loadTexts:
    ciscoQBridgeCapability.setRevisions(
        ("2011-09-27 00:00",
         "2011-07-27 00:00",
         "2008-10-28 00:00",
         "2004-01-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoQBridgeCapability.setLastUpdated("201109270000Z")
if mibBuilder.loadTexts:
    ciscoQBridgeCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoQBridgeCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoQBridgeCapability.setDescription("The capabilities description of Q-BRIDGE-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoQBridgeCapCatOSV08R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 389, 1)
)
if mibBuilder.loadTexts:
    ciscoQBridgeCapCatOSV08R0301.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                    and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoQBridgeCapCatOSV08R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoQBridgeCapCatOSV08R0301.setDescription("Q-BRIDGE-MIB capabilities.")

ciscoQBridgeCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 389, 2)
)
if mibBuilder.loadTexts:
    ciscoQBridgeCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoQBridgeCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoQBridgeCapV12R0233SXIPCat6K.setDescription("Q-BRIDGE-MIB capabilities.")

ciscoQBridgeCapNxOSV05R0201PN7K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 389, 3)
)
if mibBuilder.loadTexts:
    ciscoQBridgeCapNxOSV05R0201PN7K.setProductRelease("""\
Cisco NX-OS 5.2(1) on Nexus 7000
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoQBridgeCapNxOSV05R0201PN7K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoQBridgeCapNxOSV05R0201PN7K.setDescription("Q-BRIDGE-MIB capabilities.")

ciscoQBridgeCapV15R0001SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 389, 4)
)
if mibBuilder.loadTexts:
    ciscoQBridgeCapV15R0001SYPCat6K.setProductRelease("""\
Cisco IOS 15.0(1)SY on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoQBridgeCapV15R0001SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoQBridgeCapV15R0001SYPCat6K.setDescription("Q-BRIDGE-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-Q-BRIDGE-CAPABILITY",
    **{"ciscoQBridgeCapability": ciscoQBridgeCapability,
       "ciscoQBridgeCapCatOSV08R0301": ciscoQBridgeCapCatOSV08R0301,
       "ciscoQBridgeCapV12R0233SXIPCat6K": ciscoQBridgeCapV12R0233SXIPCat6K,
       "ciscoQBridgeCapNxOSV05R0201PN7K": ciscoQBridgeCapNxOSV05R0201PN7K,
       "ciscoQBridgeCapV15R0001SYPCat6K": ciscoQBridgeCapV15R0001SYPCat6K}
)
