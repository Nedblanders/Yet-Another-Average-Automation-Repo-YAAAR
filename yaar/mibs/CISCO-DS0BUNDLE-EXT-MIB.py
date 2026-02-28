# SNMP MIB module (CISCO-DS0BUNDLE-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS0BUNDLE-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:26 2026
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

(dsx0BundleEntry,) = mibBuilder.importSymbols(
    "CISCO-DS0BUNDLE-MIB",
    "dsx0BundleEntry")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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

ciscoDs0BundleExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33)
)
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIB.setLastUpdated("9806300000Z")
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIB.setContactInfo(" Cisco Systems, Inc. 170 West Tasman Drive, San Jose CA 95134-1706. Phone: +1 408 526 5260 Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIB.setDescription("The MIB module for managing DS0 Bundles. This MIB contains additional objects to supplement the the IETF draft ds0Bundle MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Ds0ChannelList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 4),
    )

    if mibBuilder.loadTexts:
        description = "A list of ds0 timeslots on a DS1 line. The list is specified as an OCTET STRING in which each ds0 timeslot is represented by a single bit, where timeslots 1 through 8 are represented by the bits in the first octet, timeslots 9 through 16 by the bits in the second octet, etc. In each octet, the lowest numbered timeslot is represented by the most significant bit, and the highest numbered timeslot by the least significant bit. A timeslot is present in the list when its bit is set, and absent when its bit is reset. If the OCTET STRING value has fewer bits than required to represent one or more timeslots on a DS1, then those timeslots are absent from the list. If the OCTET STRING value has more bits than required to represent the timeslots on a DS1, then the extra bits are ignored. "


# MIB Managed Objects in the order of their OIDs

_CiscoDs0BundleExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDs0BundleExtMIBObjects = _CiscoDs0BundleExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1)
)
_Cdsx0BundleConfig_ObjectIdentity = ObjectIdentity
cdsx0BundleConfig = _Cdsx0BundleConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1)
)
_Cdsx0BundleExtTable_Object = MibTable
cdsx0BundleExtTable = _Cdsx0BundleExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdsx0BundleExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtTable.setDescription("This table is used to supplement the dsx0BundleTable.")
_Cdsx0BundleExtEntry_Object = MibTableRow
cdsx0BundleExtEntry = _Cdsx0BundleExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdsx0BundleExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtEntry.setDescription("Contains objects to configure a ds0Bundle. The values of objects cdsx0BundleExtDs1Index and cdsx0BundleExtChannelMap must be specified for the associated row to become active.")
_Cdsx0BundleExtDs1Index_Type = InterfaceIndex
_Cdsx0BundleExtDs1Index_Object = MibTableColumn
cdsx0BundleExtDs1Index = _Cdsx0BundleExtDs1Index_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1, 1, 1),
    _Cdsx0BundleExtDs1Index_Type()
)
cdsx0BundleExtDs1Index.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsx0BundleExtDs1Index.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtDs1Index.setDescription("The ifIndex of the DS1 line containing the ds0 timeslots in this bundle. The ds0 bundle interface is layered on top of the DS1 line. This layering is represented in the ifStackTable. This object is not instantiated until the value is specified. The value may be set only when the ds0 bundle is created.")
_Cdsx0BundleExtChannelMap_Type = Ds0ChannelList
_Cdsx0BundleExtChannelMap_Object = MibTableColumn
cdsx0BundleExtChannelMap = _Cdsx0BundleExtChannelMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1, 1, 2),
    _Cdsx0BundleExtChannelMap_Type()
)
cdsx0BundleExtChannelMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsx0BundleExtChannelMap.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtChannelMap.setDescription("A list of ds0 timeslots that comprise this ds0 bundle. This object is not instantiated until the value is specified. The value may be set only when the ds0 bundle is created.")


class _Cdsx0BundleExtEncapType_Type(Integer32):
    """Custom type cdsx0BundleExtEncapType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("atmFuni", 2),
          ("frameRelay", 3))
    )


_Cdsx0BundleExtEncapType_Type.__name__ = "Integer32"
_Cdsx0BundleExtEncapType_Object = MibTableColumn
cdsx0BundleExtEncapType = _Cdsx0BundleExtEncapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1, 1, 3),
    _Cdsx0BundleExtEncapType_Type()
)
cdsx0BundleExtEncapType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsx0BundleExtEncapType.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtEncapType.setDescription("The type of encapsulation for this bundle. A ds0 bundle is a logical serial port. Setting this object defines the type of the serial port. If not specified, the value is none(1), indicating that the encapsulation type on this serial port is not defined. If the value is changed to atmFuni(2), the agent will create an entry in the ifTable with ifType equal to atmFuni(106). If the value is changed to frameRelay(3), the agent will create an entry in the ifTable with ifType equal to frameRelayService(44). The new atmFuni or frameRelayService interface is layered on top of the ds0 bundle interface. This layering will be represented in the ifStackTable. The value of this object can be changed only if the ifOperStatus of the associated atmFuni or frameRelayService interface is down. When the value is changed, the agent removes all existing connections on the interface, and also deletes the ifEntry that was created because of the previous value.")


class _Cdsx0BundleExtChannelRate_Type(Integer32):
    """Custom type cdsx0BundleExtChannelRate based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("rate56", 1),
          ("rate64", 2))
    )


_Cdsx0BundleExtChannelRate_Type.__name__ = "Integer32"
_Cdsx0BundleExtChannelRate_Object = MibTableColumn
cdsx0BundleExtChannelRate = _Cdsx0BundleExtChannelRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 1, 1, 1, 4),
    _Cdsx0BundleExtChannelRate_Type()
)
cdsx0BundleExtChannelRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsx0BundleExtChannelRate.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleExtChannelRate.setDescription("The data rate of each ds0 in this bundle. rate56 - 56kb/s rate64 - 64kb/s For ds0's on a T1 line, the value should be rate56(1) if 'robbed bit' signaling is used, and rate64(2) if clear channel signaling is used. For ds0's on a E1 line, the value should always be rate64(2). The value can be set only when the entry is created.")
_Cdsx0BundleInfo_ObjectIdentity = ObjectIdentity
cdsx0BundleInfo = _Cdsx0BundleInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 2)
)
_Cdsx0BundleUseTable_Object = MibTable
cdsx0BundleUseTable = _Cdsx0BundleUseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdsx0BundleUseTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleUseTable.setDescription("Shows the ds0 timeslots that are currently in use (i.e., part of a ds0 bundle) on channelized DS1 lines. There is an entry in this table for each channelized DS1 line which has an ifEntry.")
_Cdsx0BundleUseEntry_Object = MibTableRow
cdsx0BundleUseEntry = _Cdsx0BundleUseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 2, 1, 1)
)
cdsx0BundleUseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdsx0BundleUseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleUseEntry.setDescription("Contains the ds0 timeslots that are currently part of various ds0 bundles on the DS1 line identified by the ifIndex. This information can be useful for an NMS when creating new ds0 bundles on this DS1.")
_Cdsx0BundleUseDs0Used_Type = Ds0ChannelList
_Cdsx0BundleUseDs0Used_Object = MibTableColumn
cdsx0BundleUseDs0Used = _Cdsx0BundleUseDs0Used_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 1, 2, 1, 1, 1),
    _Cdsx0BundleUseDs0Used_Type()
)
cdsx0BundleUseDs0Used.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsx0BundleUseDs0Used.setStatus("current")
if mibBuilder.loadTexts:
    cdsx0BundleUseDs0Used.setDescription("A list of ds0 timeslots on this DS1 line that are currently in use, i.e., are part of some ds0 bundle.")
_CiscoDs0BundleExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDs0BundleExtMIBConformance = _CiscoDs0BundleExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3)
)
_CiscoDs0BundleExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDs0BundleExtMIBCompliances = _CiscoDs0BundleExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3, 1)
)
_CiscoDs0BundleExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDs0BundleExtMIBGroups = _CiscoDs0BundleExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3, 2)
)
dsx0BundleEntry.registerAugmentions(
    ("CISCO-DS0BUNDLE-EXT-MIB",
     "cdsx0BundleExtEntry")
)
cdsx0BundleExtEntry.setIndexNames(*dsx0BundleEntry.getIndexNames())

# Managed Objects groups

ciscoDs0BundleExtConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3, 2, 1)
)
ciscoDs0BundleExtConfigGroup.setObjects(
      *(("CISCO-DS0BUNDLE-EXT-MIB", "cdsx0BundleExtDs1Index"),
        ("CISCO-DS0BUNDLE-EXT-MIB", "cdsx0BundleExtChannelMap"),
        ("CISCO-DS0BUNDLE-EXT-MIB", "cdsx0BundleExtEncapType"),
        ("CISCO-DS0BUNDLE-EXT-MIB", "cdsx0BundleExtChannelRate"))
)
if mibBuilder.loadTexts:
    ciscoDs0BundleExtConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDs0BundleExtConfigGroup.setDescription("A collection of objects providing the ability to configure a ds0 bundle.")

ciscoDs0BundleExtInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3, 2, 2)
)
ciscoDs0BundleExtInfoGroup.setObjects(
    ("CISCO-DS0BUNDLE-EXT-MIB", "cdsx0BundleUseDs0Used")
)
if mibBuilder.loadTexts:
    ciscoDs0BundleExtInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDs0BundleExtInfoGroup.setDescription("A collection of objects providing information about which ds0 timeslots are in ds0 bundles.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDs0BundleExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 33, 3, 1, 1)
)
ciscoDs0BundleExtMIBCompliance.setObjects(
      *(("CISCO-DS0BUNDLE-EXT-MIB", "ciscoDs0BundleExtConfigGroup"),
        ("CISCO-DS0BUNDLE-EXT-MIB", "ciscoDs0BundleExtInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDs0BundleExtMIBCompliance.setDescription("The compliance statement for DS0Bundle interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS0BUNDLE-EXT-MIB",
    **{"Ds0ChannelList": Ds0ChannelList,
       "ciscoDs0BundleExtMIB": ciscoDs0BundleExtMIB,
       "ciscoDs0BundleExtMIBObjects": ciscoDs0BundleExtMIBObjects,
       "cdsx0BundleConfig": cdsx0BundleConfig,
       "cdsx0BundleExtTable": cdsx0BundleExtTable,
       "cdsx0BundleExtEntry": cdsx0BundleExtEntry,
       "cdsx0BundleExtDs1Index": cdsx0BundleExtDs1Index,
       "cdsx0BundleExtChannelMap": cdsx0BundleExtChannelMap,
       "cdsx0BundleExtEncapType": cdsx0BundleExtEncapType,
       "cdsx0BundleExtChannelRate": cdsx0BundleExtChannelRate,
       "cdsx0BundleInfo": cdsx0BundleInfo,
       "cdsx0BundleUseTable": cdsx0BundleUseTable,
       "cdsx0BundleUseEntry": cdsx0BundleUseEntry,
       "cdsx0BundleUseDs0Used": cdsx0BundleUseDs0Used,
       "ciscoDs0BundleExtMIBConformance": ciscoDs0BundleExtMIBConformance,
       "ciscoDs0BundleExtMIBCompliances": ciscoDs0BundleExtMIBCompliances,
       "ciscoDs0BundleExtMIBCompliance": ciscoDs0BundleExtMIBCompliance,
       "ciscoDs0BundleExtMIBGroups": ciscoDs0BundleExtMIBGroups,
       "ciscoDs0BundleExtConfigGroup": ciscoDs0BundleExtConfigGroup,
       "ciscoDs0BundleExtInfoGroup": ciscoDs0BundleExtInfoGroup}
)
