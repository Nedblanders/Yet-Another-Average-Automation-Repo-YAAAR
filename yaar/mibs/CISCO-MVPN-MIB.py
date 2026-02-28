# SNMP MIB module (CISCO-MVPN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MVPN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:26 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(MplsVpnRouteDistinguisher,
 mplsVpnVrfName) = mibBuilder.importSymbols(
    "MPLS-VPN-MIB",
    "MplsVpnRouteDistinguisher",
    "mplsVpnVrfName")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoMvpnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113)
)
if mibBuilder.loadTexts:
    ciscoMvpnMIB.setRevisions(
        ("2004-02-23 12:00",)
    )
if mibBuilder.loadTexts:
    ciscoMvpnMIB.setLastUpdated("200402231200Z")
if mibBuilder.loadTexts:
    ciscoMvpnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMvpnMIB.setContactInfo(" Cisco Systems, Inc. 170 Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS EMail: cs-ipmulticast@cisco.com")
if mibBuilder.loadTexts:
    ciscoMvpnMIB.setDescription("This MIB contains managed object definitions for Cisco implementation of multicast in VPNs defined by the Internet draft: draft-rosen-vpn-mcast-05.txt. Note that this MIB works along with the L3VPN-MPLS-VPN-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoMvpnNotifications_ObjectIdentity = ObjectIdentity
ciscoMvpnNotifications = _CiscoMvpnNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 0)
)
_CiscoMvpnObjects_ObjectIdentity = ObjectIdentity
ciscoMvpnObjects = _CiscoMvpnObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1)
)
_CiscoMvpnScalars_ObjectIdentity = ObjectIdentity
ciscoMvpnScalars = _CiscoMvpnScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 1)
)
_CiscoMvpnMvrfNumber_Type = Unsigned32
_CiscoMvpnMvrfNumber_Object = MibScalar
ciscoMvpnMvrfNumber = _CiscoMvpnMvrfNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 1, 1),
    _CiscoMvpnMvrfNumber_Type()
)
ciscoMvpnMvrfNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMvrfNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMvrfNumber.setDescription("The number of MVRFs that are present in this device.")


class _CiscoMvpnNotificationEnable_Type(TruthValue):
    """Custom type ciscoMvpnNotificationEnable based on TruthValue"""
    defaultValue = 2


_CiscoMvpnNotificationEnable_Type.__name__ = "TruthValue"
_CiscoMvpnNotificationEnable_Object = MibScalar
ciscoMvpnNotificationEnable = _CiscoMvpnNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 1, 2),
    _CiscoMvpnNotificationEnable_Type()
)
ciscoMvpnNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoMvpnNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnNotificationEnable.setDescription("If this object is TRUE, then the generation of all notifications defined in this MIB is enabled.")
_CiscoMvpnGeneric_ObjectIdentity = ObjectIdentity
ciscoMvpnGeneric = _CiscoMvpnGeneric_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2)
)
_CiscoMvpnGenericTable_Object = MibTable
ciscoMvpnGenericTable = _CiscoMvpnGenericTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoMvpnGenericTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenericTable.setDescription("This table gives the generic information about the MVRFs present in this device.")
_CiscoMvpnGenericEntry_Object = MibTableRow
ciscoMvpnGenericEntry = _CiscoMvpnGenericEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1, 1)
)
ciscoMvpnGenericEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
)
if mibBuilder.loadTexts:
    ciscoMvpnGenericEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenericEntry.setDescription("An entry in this table is created for every MVRF in the device. Note that many implementations may have MVRF for global VRF (VRF0) by default in the device. Also note that existence of the correspoding VRF in L3VPN-MPLS-VPN-MIB is necessary for a row to exist in this table. Deletion of corresponding VRF in L3VPN-MPLS-VPN-MIB also results in deletion of a row here. But deletion of a row ie deletion of a MVRF here does not result in the deletion of the corresponding VRF in L3VPN-MPLS-VPN-MIB.")


class _CiscoMvpnGenOperStatusChange_Type(Integer32):
    """Custom type ciscoMvpnGenOperStatusChange based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("createdMvrf", 1),
          ("deletedMvrf", 2),
          ("modifiedMvrfDefMdtConfig", 3),
          ("modifiedMvrfDataMdtConfig", 4))
    )


_CiscoMvpnGenOperStatusChange_Type.__name__ = "Integer32"
_CiscoMvpnGenOperStatusChange_Object = MibTableColumn
ciscoMvpnGenOperStatusChange = _CiscoMvpnGenOperStatusChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1, 1, 1),
    _CiscoMvpnGenOperStatusChange_Type()
)
ciscoMvpnGenOperStatusChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnGenOperStatusChange.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenOperStatusChange.setDescription("This object describes the last operational change that happened for the given MVRF. createdMvrf - indicates that the MVRF was created in the device. deletedMvrf - indicates that the MVRF was deleted from the device. A row in this table will never have ciscoMvpnGenOperStatusChange equal to deletedMvrf(2), because in that case the row itself will be deleted from the table. This value for ciscoMvpnGenOperStatusChange is defined mainly for use in ciscoMvpnMvrfChange notification. modifiedMvrfDefMdtConfig - indicates that the default MDT group for the MVRF was configured, deleted or changed. modifiedMvrfDataMdtConfig - indicates that the data MDT group range or a associated variable (like the threshold) for the MVRF was configured, deleted or changed.")
_CiscoMvpnGenOperChangeTime_Type = TimeStamp
_CiscoMvpnGenOperChangeTime_Object = MibTableColumn
ciscoMvpnGenOperChangeTime = _CiscoMvpnGenOperChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1, 1, 2),
    _CiscoMvpnGenOperChangeTime_Type()
)
ciscoMvpnGenOperChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnGenOperChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenOperChangeTime.setDescription("The time at which the last operational change for the MVRF in question took place. The last operational change is specified by ciscoMvpnGenOperStatusChange.")
_CiscoMvpnGenAssociatedInterfaces_Type = Unsigned32
_CiscoMvpnGenAssociatedInterfaces_Object = MibTableColumn
ciscoMvpnGenAssociatedInterfaces = _CiscoMvpnGenAssociatedInterfaces_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1, 1, 3),
    _CiscoMvpnGenAssociatedInterfaces_Type()
)
ciscoMvpnGenAssociatedInterfaces.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnGenAssociatedInterfaces.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenAssociatedInterfaces.setDescription("Total number of interfaces associated with this MVRF (including the MDT tunnel interface) with ifOperStatus = up(1).")
_CiscoMvpnGenRowStatus_Type = RowStatus
_CiscoMvpnGenRowStatus_Object = MibTableColumn
ciscoMvpnGenRowStatus = _CiscoMvpnGenRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 2, 1, 1, 4),
    _CiscoMvpnGenRowStatus_Type()
)
ciscoMvpnGenRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnGenRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnGenRowStatus.setDescription("This variable is used to create or delete a row in this table.")
_CiscoMvpnConfig_ObjectIdentity = ObjectIdentity
ciscoMvpnConfig = _CiscoMvpnConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3)
)
_CiscoMvpnMdtDefaultTable_Object = MibTable
ciscoMvpnMdtDefaultTable = _CiscoMvpnMdtDefaultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultTable.setDescription("This table specifies the default MDT address and the encapsulation type used for a MVRF instance.")
_CiscoMvpnMdtDefaultEntry_Object = MibTableRow
ciscoMvpnMdtDefaultEntry = _CiscoMvpnMdtDefaultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1, 1)
)
ciscoMvpnMdtDefaultEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultEntry.setDescription("An entry in this table is created for every MVRF for which a default MDT group is configured. A MVRF which does not have a default MDT group configured will not appear in this table. Creation of a row in this table is the equivalent of configuring default MDT address for the given MVRF. Deletion of a row in this table is the equivalent of deconfiguring default MDT address for the given MVRF.")
_CiscoMvpnMdtDefaultAddrType_Type = InetAddressType
_CiscoMvpnMdtDefaultAddrType_Object = MibTableColumn
ciscoMvpnMdtDefaultAddrType = _CiscoMvpnMdtDefaultAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1, 1, 1),
    _CiscoMvpnMdtDefaultAddrType_Type()
)
ciscoMvpnMdtDefaultAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultAddrType.setDescription("The Internet address type of ciscoMvpnMdtDefaultAddress.")
_CiscoMvpnMdtDefaultAddress_Type = InetAddress
_CiscoMvpnMdtDefaultAddress_Object = MibTableColumn
ciscoMvpnMdtDefaultAddress = _CiscoMvpnMdtDefaultAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1, 1, 2),
    _CiscoMvpnMdtDefaultAddress_Type()
)
ciscoMvpnMdtDefaultAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultAddress.setDescription("The default MDT address to be used for the MVRF in question.")


class _CiscoMvpnMdtEncapsType_Type(Integer32):
    """Custom type ciscoMvpnMdtEncapsType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("greIp", 1),
          ("ipIp", 2),
          ("mpls", 3))
    )


_CiscoMvpnMdtEncapsType_Type.__name__ = "Integer32"
_CiscoMvpnMdtEncapsType_Object = MibTableColumn
ciscoMvpnMdtEncapsType = _CiscoMvpnMdtEncapsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1, 1, 3),
    _CiscoMvpnMdtEncapsType_Type()
)
ciscoMvpnMdtEncapsType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtEncapsType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtEncapsType.setDescription("The encapsulation type to be used in the MVRF in question.")
_CiscoMvpnMdtDefaultRowStatus_Type = RowStatus
_CiscoMvpnMdtDefaultRowStatus_Object = MibTableColumn
ciscoMvpnMdtDefaultRowStatus = _CiscoMvpnMdtDefaultRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 1, 1, 4),
    _CiscoMvpnMdtDefaultRowStatus_Type()
)
ciscoMvpnMdtDefaultRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDefaultRowStatus.setDescription("This variable is used to create, modify or delete a row in this table.")
_CiscoMvpnMdtDataTable_Object = MibTable
ciscoMvpnMdtDataTable = _CiscoMvpnMdtDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataTable.setDescription("This table specifies the range of data MDT addresses and associated variables for a MVRF instance.")
_CiscoMvpnMdtDataEntry_Object = MibTableRow
ciscoMvpnMdtDataEntry = _CiscoMvpnMdtDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1)
)
ciscoMvpnMdtDataEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataEntry.setDescription("An entry in this table is created for every MVRF for which a data MDT group range is configured. A MVRF which does not have a data MDT group range configured will not appear in this table. Creation of a row in this table is the equivalent of configuring data MDT addresses for the given MVRF. Deletion of a row in this table is the equivalent of deconfiguring data MDT address usage in the given MVRF. Note that ciscoMvpnMdtDefaultEntry for a MVRF should be present in the device before ciscoMvpnMdtDataEntry for that MVRF can be created.")
_CiscoMvpnMdtDataRangeAddrType_Type = InetAddressType
_CiscoMvpnMdtDataRangeAddrType_Object = MibTableColumn
ciscoMvpnMdtDataRangeAddrType = _CiscoMvpnMdtDataRangeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 1),
    _CiscoMvpnMdtDataRangeAddrType_Type()
)
ciscoMvpnMdtDataRangeAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRangeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRangeAddrType.setDescription("The Internet address type of ciscoMvpnMdtDataRangeAddress.")
_CiscoMvpnMdtDataRangeAddress_Type = InetAddress
_CiscoMvpnMdtDataRangeAddress_Object = MibTableColumn
ciscoMvpnMdtDataRangeAddress = _CiscoMvpnMdtDataRangeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 2),
    _CiscoMvpnMdtDataRangeAddress_Type()
)
ciscoMvpnMdtDataRangeAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRangeAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRangeAddress.setDescription("The data MDT group range address for the given MVRF. This along with ciscoMvpnMdtDataWildcardBits gives the pool of data MDT addresses that can be used for encapsulation in the MVRF upon data MDT switchover.")
_CiscoMvpnMdtDataWildcardType_Type = InetAddressType
_CiscoMvpnMdtDataWildcardType_Object = MibTableColumn
ciscoMvpnMdtDataWildcardType = _CiscoMvpnMdtDataWildcardType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 3),
    _CiscoMvpnMdtDataWildcardType_Type()
)
ciscoMvpnMdtDataWildcardType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataWildcardType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataWildcardType.setDescription("The Internet address type of ciscoMvpnMdtDataWildcardBits.")
_CiscoMvpnMdtDataWildcardBits_Type = InetAddress
_CiscoMvpnMdtDataWildcardBits_Object = MibTableColumn
ciscoMvpnMdtDataWildcardBits = _CiscoMvpnMdtDataWildcardBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 4),
    _CiscoMvpnMdtDataWildcardBits_Type()
)
ciscoMvpnMdtDataWildcardBits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataWildcardBits.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataWildcardBits.setDescription("Wildcard bits which when used along with data MDT range address, give a pool of addresses to be used in a MVRF. For example, if ciscoMvpnMdtDataRangeAddress is 239.1.2.0 and ciscoMvpnMdtDataWildcardBits is 0.0.0.3, the possible data MDT addresses are 239.1.2.0, 239.1.2.1, 239.1.2.2 and 239.1.2.3. Note that wild card bits should be right contiguous.")


class _CiscoMvpnMdtDataThreshold_Type(Unsigned32):
    """Custom type ciscoMvpnMdtDataThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiscoMvpnMdtDataThreshold_Type.__name__ = "Unsigned32"
_CiscoMvpnMdtDataThreshold_Object = MibTableColumn
ciscoMvpnMdtDataThreshold = _CiscoMvpnMdtDataThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 5),
    _CiscoMvpnMdtDataThreshold_Type()
)
ciscoMvpnMdtDataThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataThreshold.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataThreshold.setDescription("The bandwidth threshold value which when exceeded for a multicast routing entry in the given MVRF, triggers usage of data MDT address instead of default MDT address for encapsulation.")
_CiscoMvpnMdtDataRowStatus_Type = RowStatus
_CiscoMvpnMdtDataRowStatus_Object = MibTableColumn
ciscoMvpnMdtDataRowStatus = _CiscoMvpnMdtDataRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 3, 2, 1, 6),
    _CiscoMvpnMdtDataRowStatus_Type()
)
ciscoMvpnMdtDataRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtDataRowStatus.setDescription("This variable is used to create, modify or delete a row in this table.")
_CiscoMvpnProtocol_ObjectIdentity = ObjectIdentity
ciscoMvpnProtocol = _CiscoMvpnProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4)
)
_CiscoMvpnMrouteMdtTable_Object = MibTable
ciscoMvpnMrouteMdtTable = _CiscoMvpnMrouteMdtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtTable.setDescription("Given a multicast routing entry and the context MVRF, this table provides information about the MDT group being used for encapsulating the traffic for the multicast routing entry in the provider network at the instance of querying. Note that this table is a read-only table and is the result of the default MDT and data MDT configurations and the operational conditions like the traffic rate and sometimes, the implementation choices.")
_CiscoMvpnMrouteMdtEntry_Object = MibTableRow
ciscoMvpnMrouteMdtEntry = _CiscoMvpnMrouteMdtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1)
)
ciscoMvpnMrouteMdtEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMrouteMvrfGrpAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMrouteMvrfGroup"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMrouteMvrfSrcAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMrouteMvrfSource"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMrouteUpDownStreamInfo"),
)
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtEntry.setDescription("An entry in this table exists for a multicast routing entry the traffic for which is being encapsulated in a context MVRF.")
_CiscoMvpnMrouteMvrfGrpAddrType_Type = InetAddressType
_CiscoMvpnMrouteMvrfGrpAddrType_Object = MibTableColumn
ciscoMvpnMrouteMvrfGrpAddrType = _CiscoMvpnMrouteMvrfGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 1),
    _CiscoMvpnMrouteMvrfGrpAddrType_Type()
)
ciscoMvpnMrouteMvrfGrpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfGrpAddrType.setDescription("The Internet address type of ciscoMvpnMrouteMvrfGroup.")


class _CiscoMvpnMrouteMvrfGroup_Type(InetAddress):
    """Custom type ciscoMvpnMrouteMvrfGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMrouteMvrfGroup_Type.__name__ = "InetAddress"
_CiscoMvpnMrouteMvrfGroup_Object = MibTableColumn
ciscoMvpnMrouteMvrfGroup = _CiscoMvpnMrouteMvrfGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 2),
    _CiscoMvpnMrouteMvrfGroup_Type()
)
ciscoMvpnMrouteMvrfGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfGroup.setDescription("Group adddress of multicast routing entry in question.")
_CiscoMvpnMrouteMvrfSrcAddrType_Type = InetAddressType
_CiscoMvpnMrouteMvrfSrcAddrType_Object = MibTableColumn
ciscoMvpnMrouteMvrfSrcAddrType = _CiscoMvpnMrouteMvrfSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 3),
    _CiscoMvpnMrouteMvrfSrcAddrType_Type()
)
ciscoMvpnMrouteMvrfSrcAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfSrcAddrType.setDescription("The Internet address type of ciscoMvpnMrouteMvrfSource.")


class _CiscoMvpnMrouteMvrfSource_Type(InetAddress):
    """Custom type ciscoMvpnMrouteMvrfSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMrouteMvrfSource_Type.__name__ = "InetAddress"
_CiscoMvpnMrouteMvrfSource_Object = MibTableColumn
ciscoMvpnMrouteMvrfSource = _CiscoMvpnMrouteMvrfSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 4),
    _CiscoMvpnMrouteMvrfSource_Type()
)
ciscoMvpnMrouteMvrfSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfSource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMvrfSource.setDescription("Source adddress of the multicast routing entry in question.")


class _CiscoMvpnMrouteUpDownStreamInfo_Type(Integer32):
    """Custom type ciscoMvpnMrouteUpDownStreamInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("upstream", 1),
          ("downstream", 2))
    )


_CiscoMvpnMrouteUpDownStreamInfo_Type.__name__ = "Integer32"
_CiscoMvpnMrouteUpDownStreamInfo_Object = MibTableColumn
ciscoMvpnMrouteUpDownStreamInfo = _CiscoMvpnMrouteUpDownStreamInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 5),
    _CiscoMvpnMrouteUpDownStreamInfo_Type()
)
ciscoMvpnMrouteUpDownStreamInfo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteUpDownStreamInfo.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteUpDownStreamInfo.setDescription("Indicates if this PE is the upstream (sending) or the downstream (receiving) router for the multicast routing entry specified by ciscoMvpnMrouteMvrfSource and ciscoMvpnMrouteMvrfGroup in the context MVRF specified by mplsVpnVrfName. Note that there may be two rows for the same multicast routing entry if the traffic is bi-directional, one row for PE as an upstream router the other for PE as the downstream router.")
_CiscoMvpnMrouteMdtGrpAddrType_Type = InetAddressType
_CiscoMvpnMrouteMdtGrpAddrType_Object = MibTableColumn
ciscoMvpnMrouteMdtGrpAddrType = _CiscoMvpnMrouteMdtGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 6),
    _CiscoMvpnMrouteMdtGrpAddrType_Type()
)
ciscoMvpnMrouteMdtGrpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtGrpAddrType.setDescription("The Internet address type of ciscoMvpnMrouteMdtGroup.")
_CiscoMvpnMrouteMdtGroup_Type = InetAddress
_CiscoMvpnMrouteMdtGroup_Object = MibTableColumn
ciscoMvpnMrouteMdtGroup = _CiscoMvpnMrouteMdtGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 7),
    _CiscoMvpnMrouteMdtGroup_Type()
)
ciscoMvpnMrouteMdtGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtGroup.setDescription("MDT group address used to encapsulate the multicast routing entry specified by ciscoMvpnMrouteMvrfSource and ciscoMvpnMrouteMvrfGroup in the context MVRF specified by mplsVpnVrfName.")


class _CiscoMvpnMrouteMdtType_Type(Integer32):
    """Custom type ciscoMvpnMrouteMdtType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mdtDefault", 1),
          ("mdtData", 2))
    )


_CiscoMvpnMrouteMdtType_Type.__name__ = "Integer32"
_CiscoMvpnMrouteMdtType_Object = MibTableColumn
ciscoMvpnMrouteMdtType = _CiscoMvpnMrouteMdtType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 1, 1, 8),
    _CiscoMvpnMrouteMdtType_Type()
)
ciscoMvpnMrouteMdtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMrouteMdtType.setDescription("Indicates the type of MDT group used for encapsulation.")
_CiscoMvpnBgpMdtUpdateTable_Object = MibTable
ciscoMvpnBgpMdtUpdateTable = _CiscoMvpnBgpMdtUpdateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateTable.setDescription("This table has information about the BGP advertisement of the the MDT groups. (These advertisements are generated and used for source discovery when SSM is used.)")
_CiscoMvpnBgpMdtUpdateEntry_Object = MibTableRow
ciscoMvpnBgpMdtUpdateEntry = _CiscoMvpnBgpMdtUpdateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1)
)
ciscoMvpnBgpMdtUpdateEntry.setIndexNames(
    (0, "CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdGrpAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdateGroup"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdSrcAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdateSource"),
)
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateEntry.setDescription("An entry in this table is created when a BGP advertisement of the MDT group is received and cached in the PE device. An entry in this table deleted when such a cached BGP MDT update is withdrawn.")
_CiscoMvpnBgpMdtUpdGrpAddrType_Type = InetAddressType
_CiscoMvpnBgpMdtUpdGrpAddrType_Object = MibTableColumn
ciscoMvpnBgpMdtUpdGrpAddrType = _CiscoMvpnBgpMdtUpdGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 1),
    _CiscoMvpnBgpMdtUpdGrpAddrType_Type()
)
ciscoMvpnBgpMdtUpdGrpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdGrpAddrType.setDescription("The Internet address type of ciscoMvpnBgpMdtUpdateGroup.")


class _CiscoMvpnBgpMdtUpdateGroup_Type(InetAddress):
    """Custom type ciscoMvpnBgpMdtUpdateGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnBgpMdtUpdateGroup_Type.__name__ = "InetAddress"
_CiscoMvpnBgpMdtUpdateGroup_Object = MibTableColumn
ciscoMvpnBgpMdtUpdateGroup = _CiscoMvpnBgpMdtUpdateGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 2),
    _CiscoMvpnBgpMdtUpdateGroup_Type()
)
ciscoMvpnBgpMdtUpdateGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateGroup.setDescription("MDT group address in the BGP MDT advertisement.")
_CiscoMvpnBgpMdtUpdateRd_Type = MplsVpnRouteDistinguisher
_CiscoMvpnBgpMdtUpdateRd_Object = MibTableColumn
ciscoMvpnBgpMdtUpdateRd = _CiscoMvpnBgpMdtUpdateRd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 3),
    _CiscoMvpnBgpMdtUpdateRd_Type()
)
ciscoMvpnBgpMdtUpdateRd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateRd.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateRd.setDescription("RD (route distinguisher) in the BGP MDT advertisement. This is the RD corresponding to the originator PE.")
_CiscoMvpnBgpMdtUpdSrcAddrType_Type = InetAddressType
_CiscoMvpnBgpMdtUpdSrcAddrType_Object = MibTableColumn
ciscoMvpnBgpMdtUpdSrcAddrType = _CiscoMvpnBgpMdtUpdSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 4),
    _CiscoMvpnBgpMdtUpdSrcAddrType_Type()
)
ciscoMvpnBgpMdtUpdSrcAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdSrcAddrType.setDescription("The Internet address type of ciscoMvpnBgpMdtUpdateSource.")


class _CiscoMvpnBgpMdtUpdateSource_Type(InetAddress):
    """Custom type ciscoMvpnBgpMdtUpdateSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnBgpMdtUpdateSource_Type.__name__ = "InetAddress"
_CiscoMvpnBgpMdtUpdateSource_Object = MibTableColumn
ciscoMvpnBgpMdtUpdateSource = _CiscoMvpnBgpMdtUpdateSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 5),
    _CiscoMvpnBgpMdtUpdateSource_Type()
)
ciscoMvpnBgpMdtUpdateSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateSource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateSource.setDescription("MDT source address in the BGP MDT advertisement.")
_CiscoMvpnBgpMdtUpdOrigAddrType_Type = InetAddressType
_CiscoMvpnBgpMdtUpdOrigAddrType_Object = MibTableColumn
ciscoMvpnBgpMdtUpdOrigAddrType = _CiscoMvpnBgpMdtUpdOrigAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 6),
    _CiscoMvpnBgpMdtUpdOrigAddrType_Type()
)
ciscoMvpnBgpMdtUpdOrigAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdOrigAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdOrigAddrType.setDescription("The Internet address type of ciscoMvpnBgpMdtUpdateOriginator.")
_CiscoMvpnBgpMdtUpdateOriginator_Type = InetAddress
_CiscoMvpnBgpMdtUpdateOriginator_Object = MibTableColumn
ciscoMvpnBgpMdtUpdateOriginator = _CiscoMvpnBgpMdtUpdateOriginator_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 7),
    _CiscoMvpnBgpMdtUpdateOriginator_Type()
)
ciscoMvpnBgpMdtUpdateOriginator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateOriginator.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateOriginator.setDescription("The BGP peering address of the device that originated (or advertized) the BGP MDT update.")
_CiscoMvpnBgpMdtUpdNhAddrType_Type = InetAddressType
_CiscoMvpnBgpMdtUpdNhAddrType_Object = MibTableColumn
ciscoMvpnBgpMdtUpdNhAddrType = _CiscoMvpnBgpMdtUpdNhAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 8),
    _CiscoMvpnBgpMdtUpdNhAddrType_Type()
)
ciscoMvpnBgpMdtUpdNhAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdNhAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdNhAddrType.setDescription("The Internet address type of ciscoMvpnBgpMdtUpdateNexthop.")
_CiscoMvpnBgpMdtUpdateNexthop_Type = InetAddress
_CiscoMvpnBgpMdtUpdateNexthop_Object = MibTableColumn
ciscoMvpnBgpMdtUpdateNexthop = _CiscoMvpnBgpMdtUpdateNexthop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 2, 1, 9),
    _CiscoMvpnBgpMdtUpdateNexthop_Type()
)
ciscoMvpnBgpMdtUpdateNexthop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateNexthop.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnBgpMdtUpdateNexthop.setDescription("The next-hop address (address of the border router to be used to reach the destination network) in the BGP MDT advertisement.")
_CiscoMvpnMdtJnRcvTable_Object = MibTable
ciscoMvpnMdtJnRcvTable = _CiscoMvpnMdtJnRcvTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3)
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvTable.setDescription("This table has information about the data MDT join TLVs received by a device.")
_CiscoMvpnMdtJnRcvEntry_Object = MibTableRow
ciscoMvpnMdtJnRcvEntry = _CiscoMvpnMdtJnRcvEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1)
)
ciscoMvpnMdtJnRcvEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvGrpAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvGroup"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvSrcAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvSource"),
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvEntry.setDescription("An entry in this table is created or updated for every MDT data join TLV received and cached in the device. The value of mplsVpnVrfName in such an entry specifies the name of the MVRF for which the data MDT groups from the TLVs are used.")
_CiscoMvpnMdtJnRcvGrpAddrType_Type = InetAddressType
_CiscoMvpnMdtJnRcvGrpAddrType_Object = MibTableColumn
ciscoMvpnMdtJnRcvGrpAddrType = _CiscoMvpnMdtJnRcvGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 1),
    _CiscoMvpnMdtJnRcvGrpAddrType_Type()
)
ciscoMvpnMdtJnRcvGrpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvGrpAddrType.setDescription("The Internet address type of ciscoMvpnMdtJnRcvGroup.")


class _CiscoMvpnMdtJnRcvGroup_Type(InetAddress):
    """Custom type ciscoMvpnMdtJnRcvGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMdtJnRcvGroup_Type.__name__ = "InetAddress"
_CiscoMvpnMdtJnRcvGroup_Object = MibTableColumn
ciscoMvpnMdtJnRcvGroup = _CiscoMvpnMdtJnRcvGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 2),
    _CiscoMvpnMdtJnRcvGroup_Type()
)
ciscoMvpnMdtJnRcvGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvGroup.setDescription("Data MDT group address in the MDT join TLV.")
_CiscoMvpnMdtJnRcvSrcAddrType_Type = InetAddressType
_CiscoMvpnMdtJnRcvSrcAddrType_Object = MibTableColumn
ciscoMvpnMdtJnRcvSrcAddrType = _CiscoMvpnMdtJnRcvSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 3),
    _CiscoMvpnMdtJnRcvSrcAddrType_Type()
)
ciscoMvpnMdtJnRcvSrcAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvSrcAddrType.setDescription("The Internet address type of ciscoMvpnMdtJnRcvSource.")


class _CiscoMvpnMdtJnRcvSource_Type(InetAddress):
    """Custom type ciscoMvpnMdtJnRcvSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMdtJnRcvSource_Type.__name__ = "InetAddress"
_CiscoMvpnMdtJnRcvSource_Object = MibTableColumn
ciscoMvpnMdtJnRcvSource = _CiscoMvpnMdtJnRcvSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 4),
    _CiscoMvpnMdtJnRcvSource_Type()
)
ciscoMvpnMdtJnRcvSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvSource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvSource.setDescription("Source address for the MDT multicast routing entry created following the receipt of MDT join TLV.")
_CiscoMvpnMdtJnRcvUpTime_Type = TimeInterval
_CiscoMvpnMdtJnRcvUpTime_Object = MibTableColumn
ciscoMvpnMdtJnRcvUpTime = _CiscoMvpnMdtJnRcvUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 5),
    _CiscoMvpnMdtJnRcvUpTime_Type()
)
ciscoMvpnMdtJnRcvUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvUpTime.setDescription("The time since this MDT join TLV was first received by the device.")
_CiscoMvpnMdtJnRcvExpTime_Type = TimeInterval
_CiscoMvpnMdtJnRcvExpTime_Object = MibTableColumn
ciscoMvpnMdtJnRcvExpTime = _CiscoMvpnMdtJnRcvExpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 3, 1, 6),
    _CiscoMvpnMdtJnRcvExpTime_Type()
)
ciscoMvpnMdtJnRcvExpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvExpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnRcvExpTime.setDescription("The amount of time remaining before the cache corresponding to this MDT join TLV is deleted from the device and the corresponding MDT multicast routing entry is marked as a non-MDT entry. Note that multiple TLVs for a data MDT group may be received by a device. Upon receipt, the expiry timer of an already existing entry is restarted and so ciscoMvpnMdtJnRcvExpTime is updated.")
_CiscoMvpnMdtJnSendTable_Object = MibTable
ciscoMvpnMdtJnSendTable = _CiscoMvpnMdtJnSendTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4)
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendTable.setDescription("This table specifies the data MDT Join TLVs sent by a device.")
_CiscoMvpnMdtJnSendEntry_Object = MibTableRow
ciscoMvpnMdtJnSendEntry = _CiscoMvpnMdtJnSendEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1)
)
ciscoMvpnMdtJnSendEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendGrpAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendGroup"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendSrcAddrType"),
    (0, "CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendSource"),
)
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendEntry.setDescription("Entries in this table exist for data MDT Join TLVs that are being sent by this device to other PEs.")
_CiscoMvpnMdtJnSendGrpAddrType_Type = InetAddressType
_CiscoMvpnMdtJnSendGrpAddrType_Object = MibTableColumn
ciscoMvpnMdtJnSendGrpAddrType = _CiscoMvpnMdtJnSendGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 1),
    _CiscoMvpnMdtJnSendGrpAddrType_Type()
)
ciscoMvpnMdtJnSendGrpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendGrpAddrType.setDescription("The Internet address type of ciscoMvpnMdtJnSendGroup.")


class _CiscoMvpnMdtJnSendGroup_Type(InetAddress):
    """Custom type ciscoMvpnMdtJnSendGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMdtJnSendGroup_Type.__name__ = "InetAddress"
_CiscoMvpnMdtJnSendGroup_Object = MibTableColumn
ciscoMvpnMdtJnSendGroup = _CiscoMvpnMdtJnSendGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 2),
    _CiscoMvpnMdtJnSendGroup_Type()
)
ciscoMvpnMdtJnSendGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendGroup.setDescription("This indicates the address of a multicast group in the MVRF specified by the column mplsVpnVrfName. This along with ciscoMvpnMdtJnSendSource identifies the multicast routing entry for which the MDT join TLV is sent.")
_CiscoMvpnMdtJnSendSrcAddrType_Type = InetAddressType
_CiscoMvpnMdtJnSendSrcAddrType_Object = MibTableColumn
ciscoMvpnMdtJnSendSrcAddrType = _CiscoMvpnMdtJnSendSrcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 3),
    _CiscoMvpnMdtJnSendSrcAddrType_Type()
)
ciscoMvpnMdtJnSendSrcAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendSrcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendSrcAddrType.setDescription("The Internet address type of ciscoMvpnMdtJnSendSource.")


class _CiscoMvpnMdtJnSendSource_Type(InetAddress):
    """Custom type ciscoMvpnMdtJnSendSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CiscoMvpnMdtJnSendSource_Type.__name__ = "InetAddress"
_CiscoMvpnMdtJnSendSource_Object = MibTableColumn
ciscoMvpnMdtJnSendSource = _CiscoMvpnMdtJnSendSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 4),
    _CiscoMvpnMdtJnSendSource_Type()
)
ciscoMvpnMdtJnSendSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendSource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendSource.setDescription("This indicates the address of a source in the MVRF specified by the column mplsVpnVrfName. This, along with ciscoMvpnMdtJnSendGroup identifies the multicast routing entry for which the MDT join TLV is sent.")
_CiscoMvpnMdtJnSendMdtGrpAddrType_Type = InetAddressType
_CiscoMvpnMdtJnSendMdtGrpAddrType_Object = MibTableColumn
ciscoMvpnMdtJnSendMdtGrpAddrType = _CiscoMvpnMdtJnSendMdtGrpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 5),
    _CiscoMvpnMdtJnSendMdtGrpAddrType_Type()
)
ciscoMvpnMdtJnSendMdtGrpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtGrpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtGrpAddrType.setDescription("The Internet address type of ciscoMvpnMdtJnSendMdtGroup.")
_CiscoMvpnMdtJnSendMdtGroup_Type = InetAddress
_CiscoMvpnMdtJnSendMdtGroup_Object = MibTableColumn
ciscoMvpnMdtJnSendMdtGroup = _CiscoMvpnMdtJnSendMdtGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 6),
    _CiscoMvpnMdtJnSendMdtGroup_Type()
)
ciscoMvpnMdtJnSendMdtGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtGroup.setDescription("The data MDT group in the MDT Join TLV sent.")


class _CiscoMvpnMdtJnSendMdtRefCt_Type(Unsigned32):
    """Custom type ciscoMvpnMdtJnSendMdtRefCt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiscoMvpnMdtJnSendMdtRefCt_Type.__name__ = "Unsigned32"
_CiscoMvpnMdtJnSendMdtRefCt_Object = MibTableColumn
ciscoMvpnMdtJnSendMdtRefCt = _CiscoMvpnMdtJnSendMdtRefCt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 4, 1, 7),
    _CiscoMvpnMdtJnSendMdtRefCt_Type()
)
ciscoMvpnMdtJnSendMdtRefCt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtRefCt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMdtJnSendMdtRefCt.setDescription("Indicates how many multicast routing entries in the MVRF specified by the column mplsVpnVrfName are using ciscoMvpnMdtJnSendMdtGroup for encapsulation.")
_CiscoMvpnTunnelTable_Object = MibTable
ciscoMvpnTunnelTable = _CiscoMvpnTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 5)
)
if mibBuilder.loadTexts:
    ciscoMvpnTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelTable.setDescription("This table gives information about the MVPN/MDT tunnels present in the device.")
_CiscoMvpnTunnelEntry_Object = MibTableRow
ciscoMvpnTunnelEntry = _CiscoMvpnTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 5, 1)
)
ciscoMvpnTunnelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciscoMvpnTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelEntry.setDescription("An entry in this table is created for every MVPN tunnel interface present in the device. The ifType for a MVPN tunnel is 'tunnel' (131). (A MVPN tunnel interface should have relevant generic support in the IF-MIB and in the internet draft, draft-thaler-inet-tunnel-mib. Only MVPN specific aspects of such a tunnel interface are to be specified in this table.)")
_CiscoMvpnTunnelName_Type = DisplayString
_CiscoMvpnTunnelName_Object = MibTableColumn
ciscoMvpnTunnelName = _CiscoMvpnTunnelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 5, 1, 1),
    _CiscoMvpnTunnelName_Type()
)
ciscoMvpnTunnelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelName.setDescription("The canonical name assigned to the tunnel. The ifName of this tunnel interface should have a value equal to ciscoMvpnTunnelName.")
_CiscoMvpnTunnelMvrf_Type = SnmpAdminString
_CiscoMvpnTunnelMvrf_Object = MibTableColumn
ciscoMvpnTunnelMvrf = _CiscoMvpnTunnelMvrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 1, 4, 5, 1, 2),
    _CiscoMvpnTunnelMvrf_Type()
)
ciscoMvpnTunnelMvrf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelMvrf.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelMvrf.setDescription("Name of the MVRF that this tunnel is associated with. This object has the same value as mplsVpnVrfName for the MVRF.")
_CiscoMvpnConformance_ObjectIdentity = ObjectIdentity
ciscoMvpnConformance = _CiscoMvpnConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2)
)
_CiscoMvpnGroups_ObjectIdentity = ObjectIdentity
ciscoMvpnGroups = _CiscoMvpnGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1)
)
_CiscoMvpnCompliances_ObjectIdentity = ObjectIdentity
ciscoMvpnCompliances = _CiscoMvpnCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 2)
)

# Managed Objects groups

ciscoMvpnScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 1)
)
ciscoMvpnScalarGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMvrfNumber"),
        ("CISCO-MVPN-MIB", "ciscoMvpnNotificationEnable"))
)
if mibBuilder.loadTexts:
    ciscoMvpnScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnScalarGroup.setDescription("Collection of scalar objects required for MVPN management.")

ciscoMvpnMIBGenericGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 2)
)
ciscoMvpnMIBGenericGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnGenOperStatusChange"),
        ("CISCO-MVPN-MIB", "ciscoMvpnGenOperChangeTime"),
        ("CISCO-MVPN-MIB", "ciscoMvpnGenAssociatedInterfaces"),
        ("CISCO-MVPN-MIB", "ciscoMvpnGenRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBGenericGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBGenericGroup.setDescription("Collection of objects needed for MVPN MVRF management.")

ciscoMvpnMIBMdtDefaultGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 3)
)
ciscoMvpnMIBMdtDefaultGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMdtDefaultAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDefaultAddress"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtEncapsType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDefaultRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtDefaultGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtDefaultGroup.setDescription("Collection of objects needed for MVPN default MDT group management.")

ciscoMvpnMIBMdtDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 4)
)
ciscoMvpnMIBMdtDataGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMdtDataRangeAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDataRangeAddress"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDataWildcardType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDataWildcardBits"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDataThreshold"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtDataRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtDataGroup.setDescription("Collection of objects needed for MVPN data MDT group management.")

ciscoMvpnMIBMrouteMdtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 5)
)
ciscoMvpnMIBMrouteMdtGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMrouteMdtGrpAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMrouteMdtGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMrouteMdtType"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBMrouteMdtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBMrouteMdtGroup.setDescription("Collection of objects that list sources in a MVRF and the corresponding MDT groups.")

ciscoMvpnMIBBgpMdtUpdateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 6)
)
ciscoMvpnMIBBgpMdtUpdateGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdateRd"),
        ("CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdOrigAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdateOriginator"),
        ("CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdNhAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnBgpMdtUpdateNexthop"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBBgpMdtUpdateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBBgpMdtUpdateGroup.setDescription("Collection of objects needed for MVPN BGP MDT updates related information.")

ciscoMvpnMIBMdtJnRcvGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 7)
)
ciscoMvpnMIBMdtJnRcvGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvUpTime"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtJnRcvExpTime"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtJnRcvGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtJnRcvGroup.setDescription("Collection of objects needed for management of MVPN MDT data joins received by a device.")

ciscoMvpnMIBMdtJnSendGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 8)
)
ciscoMvpnMIBMdtJnSendGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendMdtGrpAddrType"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendMdtGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMdtJnSendMdtRefCt"))
)
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtJnSendGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnMIBMdtJnSendGroup.setDescription("Collection of objects needed for management of MVPN MDT data joins received by a device.")

ciscoMvpnTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 9)
)
ciscoMvpnTunnelGroup.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnTunnelName"),
        ("CISCO-MVPN-MIB", "ciscoMvpnTunnelMvrf"))
)
if mibBuilder.loadTexts:
    ciscoMvpnTunnelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMvpnTunnelGroup.setDescription("Objects required for MDT tunnel interface management.")


# Notification objects

ciscoMvpnMvrfChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 0, 2)
)
ciscoMvpnMvrfChange.setObjects(
    ("CISCO-MVPN-MIB", "ciscoMvpnGenOperStatusChange")
)
if mibBuilder.loadTexts:
    ciscoMvpnMvrfChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMvpnMvrfChange.setDescription("A ciscoMvpnMvrfChange notification signifies a change about a MVRF in the device. The change event can be creation of the MVRF, deletion of the MVRF or an update on the default or data MDT configuration of the MVRF. The change event is indicated by ciscoMvpnGenOperStatusChange embedded in the notification. The user can then query ciscoMvpnGenericTable, ciscoMvpnMdtDefaultTable and/or ciscoMvpnMdtDataTable to get the details of the change as necessary. Note: Since the creation of a MVRF is often followed by configuration of default and data MDT groups for the MVRF, more than one (three at most) notifications for a MVRF may be generated serially, and it is really not necessary to generate all three of them. An agent may choose to generate a notification for the last event only, that is for data MDT configuration. Similarly, deletion of default or data MDT configuration on a MVRF happens before a MVRF is deleted, it is recommended that the agent send the notification for MVRF deletion event only.")


# Notifications groups

ciscoMvpnNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 1, 10)
)
ciscoMvpnNotificationGroup.setObjects(
    ("CISCO-MVPN-MIB", "ciscoMvpnMvrfChange")
)
if mibBuilder.loadTexts:
    ciscoMvpnNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMvpnNotificationGroup.setDescription("A collection of MVPN notifications.")


# Agent capabilities


# Module compliance

ciscoMvpnModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 2, 1)
)
ciscoMvpnModuleFullCompliance.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnScalarGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBGenericGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtDefaultGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtDataGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMrouteMdtGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBBgpMdtUpdateGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtJnRcvGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtJnSendGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnTunnelGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoMvpnModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMvpnModuleFullCompliance.setDescription("Compliance statement for agents that support read-create so that both configuration and monitoring can be accomplished via this MIB module.")

ciscoMvpnModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 113, 2, 2, 2)
)
ciscoMvpnModuleReadOnlyCompliance.setObjects(
      *(("CISCO-MVPN-MIB", "ciscoMvpnScalarGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBGenericGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtDefaultGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtDataGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMrouteMdtGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBBgpMdtUpdateGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtJnRcvGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnMIBMdtJnSendGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnTunnelGroup"),
        ("CISCO-MVPN-MIB", "ciscoMvpnNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoMvpnModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMvpnModuleReadOnlyCompliance.setDescription("Compliance statement for agents that support the monitoring of MVRFs via this MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MVPN-MIB",
    **{"ciscoMvpnMIB": ciscoMvpnMIB,
       "ciscoMvpnNotifications": ciscoMvpnNotifications,
       "ciscoMvpnMvrfChange": ciscoMvpnMvrfChange,
       "ciscoMvpnObjects": ciscoMvpnObjects,
       "ciscoMvpnScalars": ciscoMvpnScalars,
       "ciscoMvpnMvrfNumber": ciscoMvpnMvrfNumber,
       "ciscoMvpnNotificationEnable": ciscoMvpnNotificationEnable,
       "ciscoMvpnGeneric": ciscoMvpnGeneric,
       "ciscoMvpnGenericTable": ciscoMvpnGenericTable,
       "ciscoMvpnGenericEntry": ciscoMvpnGenericEntry,
       "ciscoMvpnGenOperStatusChange": ciscoMvpnGenOperStatusChange,
       "ciscoMvpnGenOperChangeTime": ciscoMvpnGenOperChangeTime,
       "ciscoMvpnGenAssociatedInterfaces": ciscoMvpnGenAssociatedInterfaces,
       "ciscoMvpnGenRowStatus": ciscoMvpnGenRowStatus,
       "ciscoMvpnConfig": ciscoMvpnConfig,
       "ciscoMvpnMdtDefaultTable": ciscoMvpnMdtDefaultTable,
       "ciscoMvpnMdtDefaultEntry": ciscoMvpnMdtDefaultEntry,
       "ciscoMvpnMdtDefaultAddrType": ciscoMvpnMdtDefaultAddrType,
       "ciscoMvpnMdtDefaultAddress": ciscoMvpnMdtDefaultAddress,
       "ciscoMvpnMdtEncapsType": ciscoMvpnMdtEncapsType,
       "ciscoMvpnMdtDefaultRowStatus": ciscoMvpnMdtDefaultRowStatus,
       "ciscoMvpnMdtDataTable": ciscoMvpnMdtDataTable,
       "ciscoMvpnMdtDataEntry": ciscoMvpnMdtDataEntry,
       "ciscoMvpnMdtDataRangeAddrType": ciscoMvpnMdtDataRangeAddrType,
       "ciscoMvpnMdtDataRangeAddress": ciscoMvpnMdtDataRangeAddress,
       "ciscoMvpnMdtDataWildcardType": ciscoMvpnMdtDataWildcardType,
       "ciscoMvpnMdtDataWildcardBits": ciscoMvpnMdtDataWildcardBits,
       "ciscoMvpnMdtDataThreshold": ciscoMvpnMdtDataThreshold,
       "ciscoMvpnMdtDataRowStatus": ciscoMvpnMdtDataRowStatus,
       "ciscoMvpnProtocol": ciscoMvpnProtocol,
       "ciscoMvpnMrouteMdtTable": ciscoMvpnMrouteMdtTable,
       "ciscoMvpnMrouteMdtEntry": ciscoMvpnMrouteMdtEntry,
       "ciscoMvpnMrouteMvrfGrpAddrType": ciscoMvpnMrouteMvrfGrpAddrType,
       "ciscoMvpnMrouteMvrfGroup": ciscoMvpnMrouteMvrfGroup,
       "ciscoMvpnMrouteMvrfSrcAddrType": ciscoMvpnMrouteMvrfSrcAddrType,
       "ciscoMvpnMrouteMvrfSource": ciscoMvpnMrouteMvrfSource,
       "ciscoMvpnMrouteUpDownStreamInfo": ciscoMvpnMrouteUpDownStreamInfo,
       "ciscoMvpnMrouteMdtGrpAddrType": ciscoMvpnMrouteMdtGrpAddrType,
       "ciscoMvpnMrouteMdtGroup": ciscoMvpnMrouteMdtGroup,
       "ciscoMvpnMrouteMdtType": ciscoMvpnMrouteMdtType,
       "ciscoMvpnBgpMdtUpdateTable": ciscoMvpnBgpMdtUpdateTable,
       "ciscoMvpnBgpMdtUpdateEntry": ciscoMvpnBgpMdtUpdateEntry,
       "ciscoMvpnBgpMdtUpdGrpAddrType": ciscoMvpnBgpMdtUpdGrpAddrType,
       "ciscoMvpnBgpMdtUpdateGroup": ciscoMvpnBgpMdtUpdateGroup,
       "ciscoMvpnBgpMdtUpdateRd": ciscoMvpnBgpMdtUpdateRd,
       "ciscoMvpnBgpMdtUpdSrcAddrType": ciscoMvpnBgpMdtUpdSrcAddrType,
       "ciscoMvpnBgpMdtUpdateSource": ciscoMvpnBgpMdtUpdateSource,
       "ciscoMvpnBgpMdtUpdOrigAddrType": ciscoMvpnBgpMdtUpdOrigAddrType,
       "ciscoMvpnBgpMdtUpdateOriginator": ciscoMvpnBgpMdtUpdateOriginator,
       "ciscoMvpnBgpMdtUpdNhAddrType": ciscoMvpnBgpMdtUpdNhAddrType,
       "ciscoMvpnBgpMdtUpdateNexthop": ciscoMvpnBgpMdtUpdateNexthop,
       "ciscoMvpnMdtJnRcvTable": ciscoMvpnMdtJnRcvTable,
       "ciscoMvpnMdtJnRcvEntry": ciscoMvpnMdtJnRcvEntry,
       "ciscoMvpnMdtJnRcvGrpAddrType": ciscoMvpnMdtJnRcvGrpAddrType,
       "ciscoMvpnMdtJnRcvGroup": ciscoMvpnMdtJnRcvGroup,
       "ciscoMvpnMdtJnRcvSrcAddrType": ciscoMvpnMdtJnRcvSrcAddrType,
       "ciscoMvpnMdtJnRcvSource": ciscoMvpnMdtJnRcvSource,
       "ciscoMvpnMdtJnRcvUpTime": ciscoMvpnMdtJnRcvUpTime,
       "ciscoMvpnMdtJnRcvExpTime": ciscoMvpnMdtJnRcvExpTime,
       "ciscoMvpnMdtJnSendTable": ciscoMvpnMdtJnSendTable,
       "ciscoMvpnMdtJnSendEntry": ciscoMvpnMdtJnSendEntry,
       "ciscoMvpnMdtJnSendGrpAddrType": ciscoMvpnMdtJnSendGrpAddrType,
       "ciscoMvpnMdtJnSendGroup": ciscoMvpnMdtJnSendGroup,
       "ciscoMvpnMdtJnSendSrcAddrType": ciscoMvpnMdtJnSendSrcAddrType,
       "ciscoMvpnMdtJnSendSource": ciscoMvpnMdtJnSendSource,
       "ciscoMvpnMdtJnSendMdtGrpAddrType": ciscoMvpnMdtJnSendMdtGrpAddrType,
       "ciscoMvpnMdtJnSendMdtGroup": ciscoMvpnMdtJnSendMdtGroup,
       "ciscoMvpnMdtJnSendMdtRefCt": ciscoMvpnMdtJnSendMdtRefCt,
       "ciscoMvpnTunnelTable": ciscoMvpnTunnelTable,
       "ciscoMvpnTunnelEntry": ciscoMvpnTunnelEntry,
       "ciscoMvpnTunnelName": ciscoMvpnTunnelName,
       "ciscoMvpnTunnelMvrf": ciscoMvpnTunnelMvrf,
       "ciscoMvpnConformance": ciscoMvpnConformance,
       "ciscoMvpnGroups": ciscoMvpnGroups,
       "ciscoMvpnScalarGroup": ciscoMvpnScalarGroup,
       "ciscoMvpnMIBGenericGroup": ciscoMvpnMIBGenericGroup,
       "ciscoMvpnMIBMdtDefaultGroup": ciscoMvpnMIBMdtDefaultGroup,
       "ciscoMvpnMIBMdtDataGroup": ciscoMvpnMIBMdtDataGroup,
       "ciscoMvpnMIBMrouteMdtGroup": ciscoMvpnMIBMrouteMdtGroup,
       "ciscoMvpnMIBBgpMdtUpdateGroup": ciscoMvpnMIBBgpMdtUpdateGroup,
       "ciscoMvpnMIBMdtJnRcvGroup": ciscoMvpnMIBMdtJnRcvGroup,
       "ciscoMvpnMIBMdtJnSendGroup": ciscoMvpnMIBMdtJnSendGroup,
       "ciscoMvpnTunnelGroup": ciscoMvpnTunnelGroup,
       "ciscoMvpnNotificationGroup": ciscoMvpnNotificationGroup,
       "ciscoMvpnCompliances": ciscoMvpnCompliances,
       "ciscoMvpnModuleFullCompliance": ciscoMvpnModuleFullCompliance,
       "ciscoMvpnModuleReadOnlyCompliance": ciscoMvpnModuleReadOnlyCompliance}
)
