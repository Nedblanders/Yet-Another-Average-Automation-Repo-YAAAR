# SNMP MIB module (CISCO-IETF-VRRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VRRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:38 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVrrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999)
)
if mibBuilder.loadTexts:
    ciscoVrrpMIB.setRevisions(
        ("2005-11-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVrrpMIB.setLastUpdated("200511170000Z")
if mibBuilder.loadTexts:
    ciscoVrrpMIB.setOrganization("Cisco Systems Inc")
if mibBuilder.loadTexts:
    ciscoVrrpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoVrrpMIB.setDescription("This MIB describes objects used for managing Virtual Router Redundancy Protocol (VRRP) over IPv4 and IPv6 protocols. This MIB supports VRRP for IPv4 and IPv6 protocols simultaneously running on a given interface of a router.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CVrId(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "A number which, along with IP version and interface index (IfIndex), serves to uniquely identify a virtual router on a given VRRP router. There is no relationship between VrId value used on a IPv4 interface and VrId value used on IPv6 interface. It is legal to use same VrId value on IPv4 and IPv6 interfaces."


# MIB Managed Objects in the order of their OIDs

_CVrrpNotifications_ObjectIdentity = ObjectIdentity
cVrrpNotifications = _CVrrpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0)
)
_CVrrpOperations_ObjectIdentity = ObjectIdentity
cVrrpOperations = _CVrrpOperations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1)
)


class _CVrrpNotificationCntl_Type(Integer32):
    """Custom type cVrrpNotificationCntl based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CVrrpNotificationCntl_Type.__name__ = "Integer32"
_CVrrpNotificationCntl_Object = MibScalar
cVrrpNotificationCntl = _CVrrpNotificationCntl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2),
    _CVrrpNotificationCntl_Type()
)
cVrrpNotificationCntl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVrrpNotificationCntl.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpNotificationCntl.setDescription("This object indicates whether the agent should generate the notifications defined in this MIB module. If the value of this object is 'true', then the notifications are generated. If the value of this object is 'false', then the notifications are not generated.")
_CVrrpOperationsTable_Object = MibTable
cVrrpOperationsTable = _CVrrpOperationsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7)
)
if mibBuilder.loadTexts:
    cVrrpOperationsTable.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsTable.setDescription("Unified Operations table for a VRRP router which consists of a sequence (i.e., one or more conceptual rows) of 'vrrpOperationsEntry' items.")
_CVrrpOperationsEntry_Object = MibTableRow
cVrrpOperationsEntry = _CVrrpOperationsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1)
)
cVrrpOperationsEntry.setIndexNames(
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpOperationsInetAddrType"),
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpOperationsVrId"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cVrrpOperationsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsEntry.setDescription("An entry in the cVrrpOperationsTable containing the operational characteristics of a virtual router. On a VRRP router, a given virtual router is identified by a combination of the IP version, VRID and ifIndex. Note that rows in this table can be distinguished on a multi-stacked device running VRRP over IPv4 and IPv6 on the same interface. Rows in the table cannot be modified unless the value of 'cVrrpOperationsState' has transitioned to 'initialize'")
_CVrrpOperationsInetAddrType_Type = InetAddressType
_CVrrpOperationsInetAddrType_Object = MibTableColumn
cVrrpOperationsInetAddrType = _CVrrpOperationsInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 1),
    _CVrrpOperationsInetAddrType_Type()
)
cVrrpOperationsInetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVrrpOperationsInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsInetAddrType.setDescription("The type of Internet address of CVrrpOperationsEntry. This value applies to both cVrrpOperationsMasterIpAddr and cVrrpOperationsPrimaryIpAddr.")
_CVrrpOperationsVrId_Type = CVrId
_CVrrpOperationsVrId_Object = MibTableColumn
cVrrpOperationsVrId = _CVrrpOperationsVrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 2),
    _CVrrpOperationsVrId_Type()
)
cVrrpOperationsVrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVrrpOperationsVrId.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsVrId.setDescription("This object contains the Virtual Router Identifier (VRID).")
_CVrrpOperationsVirtualMacAddr_Type = MacAddress
_CVrrpOperationsVirtualMacAddr_Object = MibTableColumn
cVrrpOperationsVirtualMacAddr = _CVrrpOperationsVirtualMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 3),
    _CVrrpOperationsVirtualMacAddr_Type()
)
cVrrpOperationsVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpOperationsVirtualMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsVirtualMacAddr.setDescription("The virtual MAC address of the virtual router. Although the value of this object can be derived from the 'cVrrpOperationsVrId' object, i.e., 00-00-5E-00-01-(VRID) for IPv4 and 00-00-5E-00-02-(VRID) for IPv6, it is defined so that it is easily obtainable by a management application and can be included in VRRP-related SNMP notifications.")


class _CVrrpOperationsState_Type(Integer32):
    """Custom type cVrrpOperationsState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("initialize", 1),
          ("backup", 2),
          ("master", 3))
    )


_CVrrpOperationsState_Type.__name__ = "Integer32"
_CVrrpOperationsState_Object = MibTableColumn
cVrrpOperationsState = _CVrrpOperationsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 4),
    _CVrrpOperationsState_Type()
)
cVrrpOperationsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpOperationsState.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsState.setDescription("The current state of the virtual router. This object has three defined values: - `initialize', which indicates that the virtual router is waiting for a startup event. - `backup', which indicates that the virtual router is monitoring the availability of the master router. - `master', which indicates that the virtual router is forwarding packets for IP addresses that are associated with this router.")


class _CVrrpOperationsPriority_Type(Integer32):
    """Custom type cVrrpOperationsPriority based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CVrrpOperationsPriority_Type.__name__ = "Integer32"
_CVrrpOperationsPriority_Object = MibTableColumn
cVrrpOperationsPriority = _CVrrpOperationsPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 5),
    _CVrrpOperationsPriority_Type()
)
cVrrpOperationsPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsPriority.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsPriority.setDescription("This object specifies the priority to be used for the virtual router master election process. Higher values imply higher priority. A priority of '0', although not settable, is sent by the master router to indicate that this router has ceased to participate in VRRP and a backup virtual router should transition to become a new master. A priority of 255 is used for the router that owns the associated IP address(es) for VRRP over IPv4 and hence not settable.")


class _CVrrpOperationsVersion_Type(Integer32):
    """Custom type cVrrpOperationsVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vrrpv2", 1),
          ("vrrpv3", 2))
    )


_CVrrpOperationsVersion_Type.__name__ = "Integer32"
_CVrrpOperationsVersion_Object = MibTableColumn
cVrrpOperationsVersion = _CVrrpOperationsVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 6),
    _CVrrpOperationsVersion_Type()
)
cVrrpOperationsVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsVersion.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsVersion.setDescription("This object contains the VRRP version on which this VRRP instance is running.")


class _CVrrpOperationsAddrCount_Type(Integer32):
    """Custom type cVrrpOperationsAddrCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CVrrpOperationsAddrCount_Type.__name__ = "Integer32"
_CVrrpOperationsAddrCount_Object = MibTableColumn
cVrrpOperationsAddrCount = _CVrrpOperationsAddrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 7),
    _CVrrpOperationsAddrCount_Type()
)
cVrrpOperationsAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpOperationsAddrCount.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsAddrCount.setDescription("The number of IP addresses that are associated with this virtual router. This number is equal to the number of rows in the cVrrpAssociatedAddrTable that correspond to a given IP version/VRID/ifIndex.")
_CVrrpOperationsMasterIpAddr_Type = InetAddress
_CVrrpOperationsMasterIpAddr_Object = MibTableColumn
cVrrpOperationsMasterIpAddr = _CVrrpOperationsMasterIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 9),
    _CVrrpOperationsMasterIpAddr_Type()
)
cVrrpOperationsMasterIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpOperationsMasterIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsMasterIpAddr.setDescription("The master router's real IP address. This is the IP address listed as the source in VRRP advertisement last received by this virtual router.")
_CVrrpOperationsPrimaryIpAddr_Type = InetAddress
_CVrrpOperationsPrimaryIpAddr_Object = MibTableColumn
cVrrpOperationsPrimaryIpAddr = _CVrrpOperationsPrimaryIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 10),
    _CVrrpOperationsPrimaryIpAddr_Type()
)
cVrrpOperationsPrimaryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsPrimaryIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsPrimaryIpAddr.setDescription("In the case where there are more than one IP Address (associated IP addresses) for a given `ifIndex', this object is used to specify the IP address that will become the cVrrpOperationsMasterIpAddr', should the virtual router transition from backup state to master.")


class _CVrrpOperationsAdvInterval_Type(TimeInterval):
    """Custom type cVrrpOperationsAdvInterval based on TimeInterval"""
    defaultValue = 100

    subtypeSpec = TimeInterval.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CVrrpOperationsAdvInterval_Type.__name__ = "TimeInterval"
_CVrrpOperationsAdvInterval_Object = MibTableColumn
cVrrpOperationsAdvInterval = _CVrrpOperationsAdvInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 11),
    _CVrrpOperationsAdvInterval_Type()
)
cVrrpOperationsAdvInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsAdvInterval.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsAdvInterval.setUnits("centiseconds")
if mibBuilder.loadTexts:
    cVrrpOperationsAdvInterval.setDescription("The time interval, in centiseconds, between sending advertisement messages. Only the master router sends VRRP advertisements.")


class _CVrrpOperationsPreemptMode_Type(TruthValue):
    """Custom type cVrrpOperationsPreemptMode based on TruthValue"""
    defaultValue = 1


_CVrrpOperationsPreemptMode_Type.__name__ = "TruthValue"
_CVrrpOperationsPreemptMode_Object = MibTableColumn
cVrrpOperationsPreemptMode = _CVrrpOperationsPreemptMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 12),
    _CVrrpOperationsPreemptMode_Type()
)
cVrrpOperationsPreemptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsPreemptMode.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsPreemptMode.setDescription("Controls whether a higher priority virtual router will preempt a lower priority master. If the value of this object is 'true', then the higer priority virtual router will preempt. If the value of this object is 'false', then the higer priority vritual router will not preempt.")


class _CVrrpOperationsAcceptMode_Type(TruthValue):
    """Custom type cVrrpOperationsAcceptMode based on TruthValue"""
    defaultValue = 2


_CVrrpOperationsAcceptMode_Type.__name__ = "TruthValue"
_CVrrpOperationsAcceptMode_Object = MibTableColumn
cVrrpOperationsAcceptMode = _CVrrpOperationsAcceptMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 13),
    _CVrrpOperationsAcceptMode_Type()
)
cVrrpOperationsAcceptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsAcceptMode.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsAcceptMode.setDescription("Controls whether a virtual router in Master state will accept packets addressed to the address owner's IPv6 address as its own if it is not the IPv6 address owner. If the value of this object is 'true', then the virtual router in Master state will accept. If the value of this object is 'false', then the virtual router in Master state will not accept.")
_CVrrpOperationsUpTime_Type = TimeStamp
_CVrrpOperationsUpTime_Object = MibTableColumn
cVrrpOperationsUpTime = _CVrrpOperationsUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 14),
    _CVrrpOperationsUpTime_Type()
)
cVrrpOperationsUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpOperationsUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsUpTime.setDescription("This is the value of the `sysUpTime' object when this virtual router (i.e., the `vrrpOperState') transitioned out of `initialized'.")
_CVrrpOperationsRowStatus_Type = RowStatus
_CVrrpOperationsRowStatus_Object = MibTableColumn
cVrrpOperationsRowStatus = _CVrrpOperationsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 7, 1, 15),
    _CVrrpOperationsRowStatus_Type()
)
cVrrpOperationsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpOperationsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsRowStatus.setDescription("The row status variable, used in accordance to installation and removal conventions for conceptual rows. The rowstatus of a currently active row in the cVrrpOperationsTable is constrained by the operational state of the corresponding virtual router. When `cVrrpOperationsRowStatus' is set to active(1), no other objects in the conceptual row can be modified. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the `cVrrpOperationsRowStatus' column will be read as notReady(3). In particular, a newly created row cannot be made active(1) until (minimally) the corresponding instance of cVrrpOperationsInetAddrType, cVrrpOperationsVrId and cVrrpOperationsPrimaryIpAddr has been set and there is at least one active row in the `cVrrpAssociatedIpAddrTable' defining an associated IP address. notInService(2) should be used to administratively bring the row down.")
_CVrrpAssociatedIpAddrTable_Object = MibTable
cVrrpAssociatedIpAddrTable = _CVrrpAssociatedIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 8)
)
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrTable.setDescription("The table of addresses associated with this virtual router.")
_CVrrpAssociatedIpAddrEntry_Object = MibTableRow
cVrrpAssociatedIpAddrEntry = _CVrrpAssociatedIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 8, 1)
)
cVrrpAssociatedIpAddrEntry.setIndexNames(
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpAssociatedInetAddrType"),
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpOperationsVrId"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpAssociatedIpAddr"),
)
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrEntry.setDescription("An entry in the table contains an IP address that is associated with a virtual router. The number of rows for a given IP version, VrID and ifIndex will equal the number of IP addresses associated (e.g., backed up) by the virtual router (equivalent to 'cVrrpOperationsIpAddrCount'). Rows in the table cannot be modified unless the value of `cVrrpOperationsState' has transitioned to `initialize'.")
_CVrrpAssociatedInetAddrType_Type = InetAddressType
_CVrrpAssociatedInetAddrType_Object = MibTableColumn
cVrrpAssociatedInetAddrType = _CVrrpAssociatedInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 8, 1, 2),
    _CVrrpAssociatedInetAddrType_Type()
)
cVrrpAssociatedInetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVrrpAssociatedInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpAssociatedInetAddrType.setDescription("The type of Internet address of VrrpAssociatedIpAddrEntry.")


class _CVrrpAssociatedIpAddr_Type(InetAddress):
    """Custom type cVrrpAssociatedIpAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_CVrrpAssociatedIpAddr_Type.__name__ = "InetAddress"
_CVrrpAssociatedIpAddr_Object = MibTableColumn
cVrrpAssociatedIpAddr = _CVrrpAssociatedIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 8, 1, 3),
    _CVrrpAssociatedIpAddr_Type()
)
cVrrpAssociatedIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddr.setDescription("The assigned IP addresses that a virtual router is responsible for backing up.")
_CVrrpAssociatedIpAddrRowStatus_Type = RowStatus
_CVrrpAssociatedIpAddrRowStatus_Object = MibTableColumn
cVrrpAssociatedIpAddrRowStatus = _CVrrpAssociatedIpAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 8, 1, 4),
    _CVrrpAssociatedIpAddrRowStatus_Type()
)
cVrrpAssociatedIpAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpAssociatedIpAddrRowStatus.setDescription("The row status variable, used according to installation and removal conventions for conceptual rows. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Setting this object to active(1) results in the addition of an associated address for a virtual router. Setting this object to createAndGo (4) results in creating a new instance of a conceptual row and setting it to active. The value of the other columns cannot be modified when the value of this object is active. Destroying the entry or setting it to destroy(6) removes the associated address from the virtual router. The use of other values is implementation-dependent.")


class _CVrrpNotificationNewMasterReason_Type(Integer32):
    """Custom type cVrrpNotificationNewMasterReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("priority", 0),
          ("preempted", 1),
          ("masterNoResponse", 2))
    )


_CVrrpNotificationNewMasterReason_Type.__name__ = "Integer32"
_CVrrpNotificationNewMasterReason_Object = MibScalar
cVrrpNotificationNewMasterReason = _CVrrpNotificationNewMasterReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 9),
    _CVrrpNotificationNewMasterReason_Type()
)
cVrrpNotificationNewMasterReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cVrrpNotificationNewMasterReason.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpNotificationNewMasterReason.setDescription("This indicates the reason for NewMaster notification. Used by cVrrpNotificationNewMaster notification.")


class _CVrrpNotificationProtoErrReason_Type(Integer32):
    """Custom type cVrrpNotificationProtoErrReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("hopLimitError", 0),
          ("versionError", 1),
          ("checksumError", 2),
          ("vridError", 3))
    )


_CVrrpNotificationProtoErrReason_Type.__name__ = "Integer32"
_CVrrpNotificationProtoErrReason_Object = MibScalar
cVrrpNotificationProtoErrReason = _CVrrpNotificationProtoErrReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 10),
    _CVrrpNotificationProtoErrReason_Type()
)
cVrrpNotificationProtoErrReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cVrrpNotificationProtoErrReason.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpNotificationProtoErrReason.setDescription("This indicates the reason for protocol error notification. Used by cVrrpNotificationProtoError notification.")
_CVrrpStatistics_ObjectIdentity = ObjectIdentity
cVrrpStatistics = _CVrrpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2)
)
_CVrrpRouterChecksumErrors_Type = Counter32
_CVrrpRouterChecksumErrors_Object = MibScalar
cVrrpRouterChecksumErrors = _CVrrpRouterChecksumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1),
    _CVrrpRouterChecksumErrors_Type()
)
cVrrpRouterChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpRouterChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpRouterChecksumErrors.setDescription("The total number of VRRP packets received with an invalid VRRP checksum value.")
_CVrrpRouterVersionErrors_Type = Counter32
_CVrrpRouterVersionErrors_Object = MibScalar
cVrrpRouterVersionErrors = _CVrrpRouterVersionErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2),
    _CVrrpRouterVersionErrors_Type()
)
cVrrpRouterVersionErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpRouterVersionErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpRouterVersionErrors.setDescription("The total number of VRRP packets received with an unknown or unsupported version number.")
_CVrrpRouterVrIdErrors_Type = Counter32
_CVrrpRouterVrIdErrors_Object = MibScalar
cVrrpRouterVrIdErrors = _CVrrpRouterVrIdErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 3),
    _CVrrpRouterVrIdErrors_Type()
)
cVrrpRouterVrIdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpRouterVrIdErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpRouterVrIdErrors.setDescription("The total number of VRRP packets received with an invalid VRID for this virtual router.")
_CVrrpRouterStatisticsTable_Object = MibTable
cVrrpRouterStatisticsTable = _CVrrpRouterStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5)
)
if mibBuilder.loadTexts:
    cVrrpRouterStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpRouterStatisticsTable.setDescription("Table of virtual router statistics.")
_CVrrpRouterStatisticsEntry_Object = MibTableRow
cVrrpRouterStatisticsEntry = _CVrrpRouterStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1)
)
cVrrpRouterStatisticsEntry.setIndexNames(
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpOperationsInetAddrType"),
    (0, "CISCO-IETF-VRRP-MIB", "cVrrpOperationsVrId"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cVrrpRouterStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpRouterStatisticsEntry.setDescription("An entry in the table, containing statistics information about a given virtual router.")
_CVrrpStatisticsBecomeMaster_Type = Counter32
_CVrrpStatisticsBecomeMaster_Object = MibTableColumn
cVrrpStatisticsBecomeMaster = _CVrrpStatisticsBecomeMaster_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 1),
    _CVrrpStatisticsBecomeMaster_Type()
)
cVrrpStatisticsBecomeMaster.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsBecomeMaster.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsBecomeMaster.setDescription("The total number of times that this virtual router's state has transitioned to MASTER. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsAdvertiseRcvd_Type = Counter32
_CVrrpStatisticsAdvertiseRcvd_Object = MibTableColumn
cVrrpStatisticsAdvertiseRcvd = _CVrrpStatisticsAdvertiseRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 2),
    _CVrrpStatisticsAdvertiseRcvd_Type()
)
cVrrpStatisticsAdvertiseRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsAdvertiseRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsAdvertiseRcvd.setDescription("The total number of VRRP advertisements received by this virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsAdvIntervalErrors_Type = Counter32
_CVrrpStatisticsAdvIntervalErrors_Object = MibTableColumn
cVrrpStatisticsAdvIntervalErrors = _CVrrpStatisticsAdvIntervalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 3),
    _CVrrpStatisticsAdvIntervalErrors_Type()
)
cVrrpStatisticsAdvIntervalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsAdvIntervalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsAdvIntervalErrors.setDescription("The total number of VRRP advertisement packets received for which the advertisement interval is different than the one configured for the local virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsIpTtlErrors_Type = Counter32
_CVrrpStatisticsIpTtlErrors_Object = MibTableColumn
cVrrpStatisticsIpTtlErrors = _CVrrpStatisticsIpTtlErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 4),
    _CVrrpStatisticsIpTtlErrors_Type()
)
cVrrpStatisticsIpTtlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsIpTtlErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsIpTtlErrors.setDescription("The total number of VRRP packets received by the Virtual router with IPv4 TTL (for VRRP over IPv4) or IPv6 Hop Limit (for VRRP over IPv6) not equal to 255. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsPriZeroPktsRcvd_Type = Counter32
_CVrrpStatisticsPriZeroPktsRcvd_Object = MibTableColumn
cVrrpStatisticsPriZeroPktsRcvd = _CVrrpStatisticsPriZeroPktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 5),
    _CVrrpStatisticsPriZeroPktsRcvd_Type()
)
cVrrpStatisticsPriZeroPktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsPriZeroPktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsPriZeroPktsRcvd.setDescription("The total number of VRRP packets received by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsPriZeroPktsSent_Type = Counter32
_CVrrpStatisticsPriZeroPktsSent_Object = MibTableColumn
cVrrpStatisticsPriZeroPktsSent = _CVrrpStatisticsPriZeroPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 6),
    _CVrrpStatisticsPriZeroPktsSent_Type()
)
cVrrpStatisticsPriZeroPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsPriZeroPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsPriZeroPktsSent.setDescription("The total number of VRRP packets sent by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsInvldTypePktsRcvd_Type = Counter32
_CVrrpStatisticsInvldTypePktsRcvd_Object = MibTableColumn
cVrrpStatisticsInvldTypePktsRcvd = _CVrrpStatisticsInvldTypePktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 7),
    _CVrrpStatisticsInvldTypePktsRcvd_Type()
)
cVrrpStatisticsInvldTypePktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsInvldTypePktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsInvldTypePktsRcvd.setDescription("The number of VRRP packets received by the virtual router with an invalid value in the 'type' field. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsAddressListErrors_Type = Counter32
_CVrrpStatisticsAddressListErrors_Object = MibTableColumn
cVrrpStatisticsAddressListErrors = _CVrrpStatisticsAddressListErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 8),
    _CVrrpStatisticsAddressListErrors_Type()
)
cVrrpStatisticsAddressListErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsAddressListErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsAddressListErrors.setDescription("The total number of VRRP packets received for which the address list contained in the packets does not match the locally configured list that corresponds to rows in the cVrrpAssociatedAddrTable for the virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsPacketLengthErrors_Type = Counter32
_CVrrpStatisticsPacketLengthErrors_Object = MibTableColumn
cVrrpStatisticsPacketLengthErrors = _CVrrpStatisticsPacketLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 11),
    _CVrrpStatisticsPacketLengthErrors_Type()
)
cVrrpStatisticsPacketLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsPacketLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsPacketLengthErrors.setDescription("The total number of packets received with a packet length less than the length of the VRRP header. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the corresponding instance of cVrrpStatisticsDiscontinuityTime.")
_CVrrpStatisticsDiscontinuityTime_Type = TimeStamp
_CVrrpStatisticsDiscontinuityTime_Object = MibTableColumn
cVrrpStatisticsDiscontinuityTime = _CVrrpStatisticsDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 12),
    _CVrrpStatisticsDiscontinuityTime_Type()
)
cVrrpStatisticsDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this entry's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CVrrpStatisticsRefreshRate_Type = Unsigned32
_CVrrpStatisticsRefreshRate_Object = MibTableColumn
cVrrpStatisticsRefreshRate = _CVrrpStatisticsRefreshRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 13),
    _CVrrpStatisticsRefreshRate_Type()
)
cVrrpStatisticsRefreshRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsRefreshRate.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsRefreshRate.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    cVrrpStatisticsRefreshRate.setDescription("The minimum reasonable polling interval for this entry. This object provides an indication of the minimum amount of time required to update the counters in this entry.")
_CVrrpStatisticsInvalidAuthType_Type = Counter32
_CVrrpStatisticsInvalidAuthType_Object = MibTableColumn
cVrrpStatisticsInvalidAuthType = _CVrrpStatisticsInvalidAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 5, 1, 14),
    _CVrrpStatisticsInvalidAuthType_Type()
)
cVrrpStatisticsInvalidAuthType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVrrpStatisticsInvalidAuthType.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsInvalidAuthType.setDescription("The total number of packets received with an unknown authentication type.")
_CVrrpConformance_ObjectIdentity = ObjectIdentity
cVrrpConformance = _CVrrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3)
)
_CVrrpMIBCompliances_ObjectIdentity = ObjectIdentity
cVrrpMIBCompliances = _CVrrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1)
)
_CVrrpMIBGroups_ObjectIdentity = ObjectIdentity
cVrrpMIBGroups = _CVrrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 2)
)

# Managed Objects groups

cVrrpOperationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 2, 5)
)
cVrrpOperationsGroup.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpNotificationCntl"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsVirtualMacAddr"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsState"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsPriority"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsMasterIpAddr"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsVersion"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsAdvInterval"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsPreemptMode"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsAcceptMode"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsUpTime"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsRowStatus"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsAddrCount"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpOperationsPrimaryIpAddr"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpAssociatedIpAddrRowStatus"))
)
if mibBuilder.loadTexts:
    cVrrpOperationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpOperationsGroup.setDescription("Conformance group for VRRP over IPv4 and IPv6 operations.")

cVrrpStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 2, 6)
)
cVrrpStatisticsGroup.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpRouterChecksumErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpRouterVersionErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpRouterVrIdErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsBecomeMaster"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsAdvertiseRcvd"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsAdvIntervalErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsPriZeroPktsRcvd"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsPriZeroPktsSent"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsInvldTypePktsRcvd"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsIpTtlErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsAddressListErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsPacketLengthErrors"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsDiscontinuityTime"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsRefreshRate"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsInvalidAuthType"))
)
if mibBuilder.loadTexts:
    cVrrpStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpStatisticsGroup.setDescription("Conformance group for VRRP over IPv4 and IPv6 statistics.")

cVrrpNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 2, 8)
)
cVrrpNotificationInfoGroup.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpNotificationNewMasterReason"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationProtoErrReason"))
)
if mibBuilder.loadTexts:
    cVrrpNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cVrrpNotificationInfoGroup.setDescription("Conformance group for objects contained in VRRP notifications.")


# Notification objects

cVrrpNotificationNewMaster = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0, 1)
)
cVrrpNotificationNewMaster.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpOperationsMasterIpAddr"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationNewMasterReason"))
)
if mibBuilder.loadTexts:
    cVrrpNotificationNewMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVrrpNotificationNewMaster.setDescription("The newMaster notification indicates that the sending agent has transitioned to 'Master' state.")

cVrrpNotificationProtoError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0, 3)
)
cVrrpNotificationProtoError.setObjects(
    ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationProtoErrReason")
)
if mibBuilder.loadTexts:
    cVrrpNotificationProtoError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVrrpNotificationProtoError.setDescription("The error notification indicates that the sending agent has encountered the protocol error indicated by the value of cVrrpNotificationProtoErrorReason.")


# Notifications groups

cVrrpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 2, 9)
)
cVrrpNotificationsGroup.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpNotificationNewMaster"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationProtoError"))
)
if mibBuilder.loadTexts:
    cVrrpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVrrpNotificationsGroup.setDescription("The VRRP MIB Notification Group.")


# Agent capabilities


# Module compliance

cVrrpMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 2)
)
cVrrpMIBCompliance2.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpOperationsGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationInfoGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cVrrpMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVrrpMIBCompliance2.setDescription("The compliance statement for both VRRP for IPv4 and VRRP for IPv6 implementations.")

cVrrpMIBReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 3, 1, 3)
)
cVrrpMIBReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-VRRP-MIB", "cVrrpOperationsGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpStatisticsGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationInfoGroup"),
        ("CISCO-IETF-VRRP-MIB", "cVrrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cVrrpMIBReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVrrpMIBReadOnlyCompliance.setDescription("The read-only compliance statement for all VRRP implementations VRRP for IPv4 and IPv6.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VRRP-MIB",
    **{"CVrId": CVrId,
       "ciscoVrrpMIB": ciscoVrrpMIB,
       "cVrrpNotifications": cVrrpNotifications,
       "cVrrpNotificationNewMaster": cVrrpNotificationNewMaster,
       "cVrrpNotificationProtoError": cVrrpNotificationProtoError,
       "cVrrpOperations": cVrrpOperations,
       "cVrrpNotificationCntl": cVrrpNotificationCntl,
       "cVrrpOperationsTable": cVrrpOperationsTable,
       "cVrrpOperationsEntry": cVrrpOperationsEntry,
       "cVrrpOperationsInetAddrType": cVrrpOperationsInetAddrType,
       "cVrrpOperationsVrId": cVrrpOperationsVrId,
       "cVrrpOperationsVirtualMacAddr": cVrrpOperationsVirtualMacAddr,
       "cVrrpOperationsState": cVrrpOperationsState,
       "cVrrpOperationsPriority": cVrrpOperationsPriority,
       "cVrrpOperationsVersion": cVrrpOperationsVersion,
       "cVrrpOperationsAddrCount": cVrrpOperationsAddrCount,
       "cVrrpOperationsMasterIpAddr": cVrrpOperationsMasterIpAddr,
       "cVrrpOperationsPrimaryIpAddr": cVrrpOperationsPrimaryIpAddr,
       "cVrrpOperationsAdvInterval": cVrrpOperationsAdvInterval,
       "cVrrpOperationsPreemptMode": cVrrpOperationsPreemptMode,
       "cVrrpOperationsAcceptMode": cVrrpOperationsAcceptMode,
       "cVrrpOperationsUpTime": cVrrpOperationsUpTime,
       "cVrrpOperationsRowStatus": cVrrpOperationsRowStatus,
       "cVrrpAssociatedIpAddrTable": cVrrpAssociatedIpAddrTable,
       "cVrrpAssociatedIpAddrEntry": cVrrpAssociatedIpAddrEntry,
       "cVrrpAssociatedInetAddrType": cVrrpAssociatedInetAddrType,
       "cVrrpAssociatedIpAddr": cVrrpAssociatedIpAddr,
       "cVrrpAssociatedIpAddrRowStatus": cVrrpAssociatedIpAddrRowStatus,
       "cVrrpNotificationNewMasterReason": cVrrpNotificationNewMasterReason,
       "cVrrpNotificationProtoErrReason": cVrrpNotificationProtoErrReason,
       "cVrrpStatistics": cVrrpStatistics,
       "cVrrpRouterChecksumErrors": cVrrpRouterChecksumErrors,
       "cVrrpRouterVersionErrors": cVrrpRouterVersionErrors,
       "cVrrpRouterVrIdErrors": cVrrpRouterVrIdErrors,
       "cVrrpRouterStatisticsTable": cVrrpRouterStatisticsTable,
       "cVrrpRouterStatisticsEntry": cVrrpRouterStatisticsEntry,
       "cVrrpStatisticsBecomeMaster": cVrrpStatisticsBecomeMaster,
       "cVrrpStatisticsAdvertiseRcvd": cVrrpStatisticsAdvertiseRcvd,
       "cVrrpStatisticsAdvIntervalErrors": cVrrpStatisticsAdvIntervalErrors,
       "cVrrpStatisticsIpTtlErrors": cVrrpStatisticsIpTtlErrors,
       "cVrrpStatisticsPriZeroPktsRcvd": cVrrpStatisticsPriZeroPktsRcvd,
       "cVrrpStatisticsPriZeroPktsSent": cVrrpStatisticsPriZeroPktsSent,
       "cVrrpStatisticsInvldTypePktsRcvd": cVrrpStatisticsInvldTypePktsRcvd,
       "cVrrpStatisticsAddressListErrors": cVrrpStatisticsAddressListErrors,
       "cVrrpStatisticsPacketLengthErrors": cVrrpStatisticsPacketLengthErrors,
       "cVrrpStatisticsDiscontinuityTime": cVrrpStatisticsDiscontinuityTime,
       "cVrrpStatisticsRefreshRate": cVrrpStatisticsRefreshRate,
       "cVrrpStatisticsInvalidAuthType": cVrrpStatisticsInvalidAuthType,
       "cVrrpConformance": cVrrpConformance,
       "cVrrpMIBCompliances": cVrrpMIBCompliances,
       "cVrrpMIBCompliance2": cVrrpMIBCompliance2,
       "cVrrpMIBReadOnlyCompliance": cVrrpMIBReadOnlyCompliance,
       "cVrrpMIBGroups": cVrrpMIBGroups,
       "cVrrpOperationsGroup": cVrrpOperationsGroup,
       "cVrrpStatisticsGroup": cVrrpStatisticsGroup,
       "cVrrpNotificationInfoGroup": cVrrpNotificationInfoGroup,
       "cVrrpNotificationsGroup": cVrrpNotificationsGroup}
)
