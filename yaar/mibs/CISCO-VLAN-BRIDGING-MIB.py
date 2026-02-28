# SNMP MIB module (CISCO-VLAN-BRIDGING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-BRIDGE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:13:51 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(vtpVlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "vtpVlanIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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

ciscoVlanBridgingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56)
)
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIB.setRevisions(
        ("1996-09-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIB.setLastUpdated("9609120000Z")
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vlans@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIB.setDescription("A set of managed objects for optimizing access to bridging related data from RFC 1493. This MIB is modeled after portions of RFC 1493, adding VLAN ID based indexing and bitmapped encoding of frequently accessed data.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVlanBridgingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVlanBridgingMIBObjects = _CiscoVlanBridgingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 1)
)
_CvbStp_ObjectIdentity = ObjectIdentity
cvbStp = _CvbStp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 1, 1)
)
_CvbStpTable_Object = MibTable
cvbStpTable = _CvbStpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvbStpTable.setStatus("current")
if mibBuilder.loadTexts:
    cvbStpTable.setDescription("This table contains device STP status information for each VLAN.")
_CvbStpEntry_Object = MibTableRow
cvbStpEntry = _CvbStpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 1, 1, 1, 1)
)
cvbStpEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
)
if mibBuilder.loadTexts:
    cvbStpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvbStpEntry.setDescription("Device STP status for specified VLAN.")


class _CvbStpForwardingMap_Type(OctetString):
    """Custom type cvbStpForwardingMap based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CvbStpForwardingMap_Type.__name__ = "OctetString"
_CvbStpForwardingMap_Object = MibTableColumn
cvbStpForwardingMap = _CvbStpForwardingMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 1, 1, 1, 1, 2),
    _CvbStpForwardingMap_Type()
)
cvbStpForwardingMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvbStpForwardingMap.setStatus("current")
if mibBuilder.loadTexts:
    cvbStpForwardingMap.setDescription("An indication of which ports are forwarding by spanning tree for the specified VLAN. The octet string contains one bit per port on the bridge for the specified VLAN. Each bit within the octet string represents one port of the device. The ordering of ports represented within the octet string is in the same order as in the RFC 1493 dot1dStpPortTable. The bit value interpretation is related to RFC 1493 dot1dStpPortState values is as follows: 1 = forwarding 0 = disabled, blocking, listening, learning, broken, or nonexistent")
_CiscoVlanBridgingMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVlanBridgingMIBConformance = _CiscoVlanBridgingMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 3)
)
_CiscoVlanBridgingMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVlanBridgingMIBCompliances = _CiscoVlanBridgingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 3, 1)
)
_CiscoVlanBridgingMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVlanBridgingMIBGroups = _CiscoVlanBridgingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 3, 2)
)

# Managed Objects groups

ciscoVlanBridgingMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 3, 2, 1)
)
ciscoVlanBridgingMIBGroup.setObjects(
    ("CISCO-VLAN-BRIDGING-MIB", "cvbStpForwardingMap")
)
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIBGroup.setDescription("A collection of objects providing the VLAN bridging MIB capability.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVlanBridgingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 56, 3, 1, 1)
)
ciscoVlanBridgingMIBCompliance.setObjects(
    ("CISCO-VLAN-BRIDGING-MIB", "ciscoVlanBridgingMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVlanBridgingMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco VLAN Bridging MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-BRIDGING-MIB",
    **{"ciscoVlanBridgingMIB": ciscoVlanBridgingMIB,
       "ciscoVlanBridgingMIBObjects": ciscoVlanBridgingMIBObjects,
       "cvbStp": cvbStp,
       "cvbStpTable": cvbStpTable,
       "cvbStpEntry": cvbStpEntry,
       "cvbStpForwardingMap": cvbStpForwardingMap,
       "ciscoVlanBridgingMIBConformance": ciscoVlanBridgingMIBConformance,
       "ciscoVlanBridgingMIBCompliances": ciscoVlanBridgingMIBCompliances,
       "ciscoVlanBridgingMIBCompliance": ciscoVlanBridgingMIBCompliance,
       "ciscoVlanBridgingMIBGroups": ciscoVlanBridgingMIBGroups,
       "ciscoVlanBridgingMIBGroup": ciscoVlanBridgingMIBGroup}
)
