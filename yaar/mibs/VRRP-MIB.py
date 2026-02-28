# SNMP MIB module (VRRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\VRRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:40:11 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

vrrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 68)
)
if mibBuilder.loadTexts:
    vrrpMIB.setRevisions(
        ("2000-03-03 00:00",)
    )
if mibBuilder.loadTexts:
    vrrpMIB.setLastUpdated("200003030000Z")
if mibBuilder.loadTexts:
    vrrpMIB.setOrganization("IETF VRRP Working Group")
if mibBuilder.loadTexts:
    vrrpMIB.setContactInfo("Brian R. Jewell Postal: Copper Mountain Networks, Inc. 2470 Embarcadero Way Palo Alto, California 94303 Tel: +1 650 687 3367 E-Mail: bjewell@coppermountain.com")
if mibBuilder.loadTexts:
    vrrpMIB.setDescription("This MIB describes objects used for managing Virtual Router Redundancy Protocol (VRRP) routers.")


# Types definitions


# TEXTUAL-CONVENTIONS



class VrId(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "A number which, along with an interface index (ifIndex), serves to uniquely identify a virtual router on a given VRRP router. A set of one or more associated addresses is assigned to a VRID."


# MIB Managed Objects in the order of their OIDs

_VrrpNotifications_ObjectIdentity = ObjectIdentity
vrrpNotifications = _VrrpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 0)
)
_VrrpOperations_ObjectIdentity = ObjectIdentity
vrrpOperations = _VrrpOperations_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 1)
)
_VrrpNodeVersion_Type = Integer32
_VrrpNodeVersion_Object = MibScalar
vrrpNodeVersion = _VrrpNodeVersion_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 1),
    _VrrpNodeVersion_Type()
)
vrrpNodeVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpNodeVersion.setStatus("current")
if mibBuilder.loadTexts:
    vrrpNodeVersion.setDescription("This value identifies the particular version of the VRRP supported by this node.")


class _VrrpNotificationCntl_Type(Integer32):
    """Custom type vrrpNotificationCntl based on Integer32"""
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


_VrrpNotificationCntl_Type.__name__ = "Integer32"
_VrrpNotificationCntl_Object = MibScalar
vrrpNotificationCntl = _VrrpNotificationCntl_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 2),
    _VrrpNotificationCntl_Type()
)
vrrpNotificationCntl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vrrpNotificationCntl.setStatus("current")
if mibBuilder.loadTexts:
    vrrpNotificationCntl.setDescription("Indicates whether the VRRP-enabled router will generate SNMP traps for events defined in this MIB. 'Enabled' results in SNMP traps; 'disabled', no traps are sent.")
_VrrpOperTable_Object = MibTable
vrrpOperTable = _VrrpOperTable_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3)
)
if mibBuilder.loadTexts:
    vrrpOperTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperTable.setDescription("Operations table for a VRRP router which consists of a sequence (i.e., one or more conceptual rows) of 'vrrpOperEntry' items.")
_VrrpOperEntry_Object = MibTableRow
vrrpOperEntry = _VrrpOperEntry_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1)
)
vrrpOperEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "VRRP-MIB", "vrrpOperVrId"),
)
if mibBuilder.loadTexts:
    vrrpOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperEntry.setDescription("An entry in the vrrpOperTable containing the operational characteristics of a virtual router. On a VRRP router, a given virtual router is identified by a combination of the IF index and VRID. Rows in the table cannot be modified unless the value of `vrrpOperAdminState' is `disabled' and the `vrrpOperState' has transitioned to `initialize'.")
_VrrpOperVrId_Type = VrId
_VrrpOperVrId_Object = MibTableColumn
vrrpOperVrId = _VrrpOperVrId_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 1),
    _VrrpOperVrId_Type()
)
vrrpOperVrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vrrpOperVrId.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperVrId.setDescription("This object contains the Virtual Router Identifier (VRID).")
_VrrpOperVirtualMacAddr_Type = MacAddress
_VrrpOperVirtualMacAddr_Object = MibTableColumn
vrrpOperVirtualMacAddr = _VrrpOperVirtualMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 2),
    _VrrpOperVirtualMacAddr_Type()
)
vrrpOperVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpOperVirtualMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperVirtualMacAddr.setDescription("The virtual MAC address of the virtual router. Although this object can be derived from the 'vrrpOperVrId' object, it is defined so that it is easily obtainable by a management application and can be included in VRRP-related SNMP traps.")


class _VrrpOperState_Type(Integer32):
    """Custom type vrrpOperState based on Integer32"""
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


_VrrpOperState_Type.__name__ = "Integer32"
_VrrpOperState_Object = MibTableColumn
vrrpOperState = _VrrpOperState_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 3),
    _VrrpOperState_Type()
)
vrrpOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpOperState.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperState.setDescription("The current state of the virtual router. This object has three defined values: - `initialize', which indicates that all the virtual router is waiting for a startup event. - `backup', which indicates the virtual router is monitoring the availability of the master router. - `master', which indicates that the virtual router is forwarding packets for IP addresses that are associated with this router. Setting the `vrrpOperAdminState' object (below) initiates transitions in the value of this object.")


class _VrrpOperAdminState_Type(Integer32):
    """Custom type vrrpOperAdminState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_VrrpOperAdminState_Type.__name__ = "Integer32"
_VrrpOperAdminState_Object = MibTableColumn
vrrpOperAdminState = _VrrpOperAdminState_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 4),
    _VrrpOperAdminState_Type()
)
vrrpOperAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperAdminState.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperAdminState.setDescription("This object will enable/disable the virtual router function. Setting the value to `up', will transition the state of the virtual router from `initialize' to `backup' or `master', depending on the value of `vrrpOperPriority'. Setting the value to `down', will transition the router from `master' or `backup' to `initialize'. State transitions may not be immediate; they sometimes depend on other factors, such as the interface (IF) state. The `vrrpOperAdminState' object must be set to `down' prior to modifying the other read-create objects in the conceptual row. The value of the `vrrpOperRowStatus' object (below) must be `active', signifying that the conceptual row is valid (i.e., the objects are correctly set), in order for this object to be set to `up'.")


class _VrrpOperPriority_Type(Integer32):
    """Custom type vrrpOperPriority based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VrrpOperPriority_Type.__name__ = "Integer32"
_VrrpOperPriority_Object = MibTableColumn
vrrpOperPriority = _VrrpOperPriority_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 5),
    _VrrpOperPriority_Type()
)
vrrpOperPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperPriority.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperPriority.setDescription("This object specifies the priority to be used for the virtual router master election process. Higher values imply higher priority. A priority of '0', although not settable, is sent by the master router to indicate that this router has ceased to participate in VRRP and a backup virtual router should transition to become a new master. A priority of 255 is used for the router that owns the associated IP address(es).")


class _VrrpOperIpAddrCount_Type(Integer32):
    """Custom type vrrpOperIpAddrCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VrrpOperIpAddrCount_Type.__name__ = "Integer32"
_VrrpOperIpAddrCount_Object = MibTableColumn
vrrpOperIpAddrCount = _VrrpOperIpAddrCount_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 6),
    _VrrpOperIpAddrCount_Type()
)
vrrpOperIpAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpOperIpAddrCount.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperIpAddrCount.setDescription("The number of IP addresses that are associated with this virtual router. This number is equal to the number of rows in the vrrpAssoIpAddrTable that correspond to a given IF index/VRID pair.")
_VrrpOperMasterIpAddr_Type = IpAddress
_VrrpOperMasterIpAddr_Object = MibTableColumn
vrrpOperMasterIpAddr = _VrrpOperMasterIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 7),
    _VrrpOperMasterIpAddr_Type()
)
vrrpOperMasterIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpOperMasterIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperMasterIpAddr.setDescription("The master router's real (primary) IP address. This is the IP address listed as the source in VRRP advertisement last received by this virtual router.")


class _VrrpOperPrimaryIpAddr_Type(IpAddress):
    """Custom type vrrpOperPrimaryIpAddr based on IpAddress"""
    defaultHexValue = "00000000"


_VrrpOperPrimaryIpAddr_Type.__name__ = "IpAddress"
_VrrpOperPrimaryIpAddr_Object = MibTableColumn
vrrpOperPrimaryIpAddr = _VrrpOperPrimaryIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 8),
    _VrrpOperPrimaryIpAddr_Type()
)
vrrpOperPrimaryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperPrimaryIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperPrimaryIpAddr.setDescription("In the case where there is more than one IP address for a given `ifIndex', this object is used to specify the IP address that will become the `vrrpOperMasterIpAddr', should the virtual router transition from backup to master. If this object is set to 0.0.0.0, the IP address which is numerically lowest will be selected.")


class _VrrpOperAuthType_Type(Integer32):
    """Custom type vrrpOperAuthType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAuthentication", 1),
          ("simpleTextPassword", 2),
          ("ipAuthenticationHeader", 3))
    )


_VrrpOperAuthType_Type.__name__ = "Integer32"
_VrrpOperAuthType_Object = MibTableColumn
vrrpOperAuthType = _VrrpOperAuthType_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 9),
    _VrrpOperAuthType_Type()
)
vrrpOperAuthType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperAuthType.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperAuthType.setDescription("Authentication type used for VRRP protocol exchanges between virtual routers. This value of this object is the same for a given ifIndex. New enumerations to this list can only be added via a new RFC on the standards track.")


class _VrrpOperAuthKey_Type(OctetString):
    """Custom type vrrpOperAuthKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_VrrpOperAuthKey_Type.__name__ = "OctetString"
_VrrpOperAuthKey_Object = MibTableColumn
vrrpOperAuthKey = _VrrpOperAuthKey_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 10),
    _VrrpOperAuthKey_Type()
)
vrrpOperAuthKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperAuthKey.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperAuthKey.setDescription("The Authentication Key. This object is set according to the value of the 'vrrpOperAuthType' object ('simpleTextPassword' or 'ipAuthenticationHeader'). If the length of the value is less than 16 octets, the agent will left adjust and zero fill to 16 octets. The value of this object is the same for a given ifIndex. When read, vrrpOperAuthKey always returns an Octet String of length zero.")


class _VrrpOperAdvertisementInterval_Type(Integer32):
    """Custom type vrrpOperAdvertisementInterval based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VrrpOperAdvertisementInterval_Type.__name__ = "Integer32"
_VrrpOperAdvertisementInterval_Object = MibTableColumn
vrrpOperAdvertisementInterval = _VrrpOperAdvertisementInterval_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 11),
    _VrrpOperAdvertisementInterval_Type()
)
vrrpOperAdvertisementInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperAdvertisementInterval.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperAdvertisementInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    vrrpOperAdvertisementInterval.setDescription("The time interval, in seconds, between sending advertisement messages. Only the master router sends VRRP advertisements.")


class _VrrpOperPreemptMode_Type(TruthValue):
    """Custom type vrrpOperPreemptMode based on TruthValue"""
    defaultValue = 1


_VrrpOperPreemptMode_Type.__name__ = "TruthValue"
_VrrpOperPreemptMode_Object = MibTableColumn
vrrpOperPreemptMode = _VrrpOperPreemptMode_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 12),
    _VrrpOperPreemptMode_Type()
)
vrrpOperPreemptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperPreemptMode.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperPreemptMode.setDescription("Controls whether a higher priority virtual router will preempt a lower priority master.")
_VrrpOperVirtualRouterUpTime_Type = TimeStamp
_VrrpOperVirtualRouterUpTime_Object = MibTableColumn
vrrpOperVirtualRouterUpTime = _VrrpOperVirtualRouterUpTime_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 13),
    _VrrpOperVirtualRouterUpTime_Type()
)
vrrpOperVirtualRouterUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpOperVirtualRouterUpTime.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperVirtualRouterUpTime.setDescription("This is the value of the `sysUpTime' object when this virtual router (i.e., the `vrrpOperState') transitioned out of `initialized'.")


class _VrrpOperProtocol_Type(Integer32):
    """Custom type vrrpOperProtocol based on Integer32"""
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
        *(("ip", 1),
          ("bridge", 2),
          ("decnet", 3),
          ("other", 4))
    )


_VrrpOperProtocol_Type.__name__ = "Integer32"
_VrrpOperProtocol_Object = MibTableColumn
vrrpOperProtocol = _VrrpOperProtocol_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 14),
    _VrrpOperProtocol_Type()
)
vrrpOperProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperProtocol.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperProtocol.setDescription("The particular protocol being controlled by this Virtual Router. New enumerations to this list can only be added via a new RFC on the standards track.")
_VrrpOperRowStatus_Type = RowStatus
_VrrpOperRowStatus_Object = MibTableColumn
vrrpOperRowStatus = _VrrpOperRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 3, 1, 15),
    _VrrpOperRowStatus_Type()
)
vrrpOperRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpOperRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperRowStatus.setDescription("The row status variable, used in accordance to installation and removal conventions for conceptual rows. The rowstatus of a currently active row in the vrrpOperTable is constrained by the operational state of the corresponding virtual router. When `vrrpOperRowStatus' is set to active(1), no other objects in the conceptual row, with the exception of `vrrpOperAdminState', can be modified. Prior to setting the `vrrpOperRowStatus' object from `active' to a different value, the `vrrpOperAdminState' object must be set to `down' and the `vrrpOperState' object be transitioned to `initialize'. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the `vrrpOperRowStatus' column will be read as notReady(3). In particular, a newly created row cannot be made active(1) until (minimally) the corresponding instance of `vrrpOperVrId' has been set and there is at least one active row in the `vrrpAssoIpAddrTable' defining an associated IP address for the virtual router.")
_VrrpAssoIpAddrTable_Object = MibTable
vrrpAssoIpAddrTable = _VrrpAssoIpAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 4)
)
if mibBuilder.loadTexts:
    vrrpAssoIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpAssoIpAddrTable.setDescription("The table of addresses associated with this virtual router.")
_VrrpAssoIpAddrEntry_Object = MibTableRow
vrrpAssoIpAddrEntry = _VrrpAssoIpAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 4, 1)
)
vrrpAssoIpAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "VRRP-MIB", "vrrpOperVrId"),
    (0, "VRRP-MIB", "vrrpAssoIpAddr"),
)
if mibBuilder.loadTexts:
    vrrpAssoIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpAssoIpAddrEntry.setDescription("An entry in the table contains an IP address that is associated with a virtual router. The number of rows for a given ifIndex and VrId will equal the number of IP addresses associated (e.g., backed up) by the virtual router (equivalent to 'vrrpOperIpAddrCount'). Rows in the table cannot be modified unless the value of `vrrpOperAdminState' is `disabled' and the `vrrpOperState' has transitioned to `initialize'.")
_VrrpAssoIpAddr_Type = IpAddress
_VrrpAssoIpAddr_Object = MibTableColumn
vrrpAssoIpAddr = _VrrpAssoIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 4, 1, 1),
    _VrrpAssoIpAddr_Type()
)
vrrpAssoIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vrrpAssoIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpAssoIpAddr.setDescription("The assigned IP addresses that a virtual router is responsible for backing up.")
_VrrpAssoIpAddrRowStatus_Type = RowStatus
_VrrpAssoIpAddrRowStatus_Object = MibTableColumn
vrrpAssoIpAddrRowStatus = _VrrpAssoIpAddrRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 4, 1, 2),
    _VrrpAssoIpAddrRowStatus_Type()
)
vrrpAssoIpAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpAssoIpAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vrrpAssoIpAddrRowStatus.setDescription("The row status variable, used according to installation and removal conventions for conceptual rows. Setting this object to active(1) or createAndGo(4) results in the addition of an associated address for a virtual router. Destroying the entry or setting it to notInService(2) removes the associated address from the virtual router. The use of other values is implementation-dependent.")
_VrrpTrapPacketSrc_Type = IpAddress
_VrrpTrapPacketSrc_Object = MibScalar
vrrpTrapPacketSrc = _VrrpTrapPacketSrc_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 5),
    _VrrpTrapPacketSrc_Type()
)
vrrpTrapPacketSrc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    vrrpTrapPacketSrc.setStatus("current")
if mibBuilder.loadTexts:
    vrrpTrapPacketSrc.setDescription("The IP address of an inbound VRRP packet. Used by vrrpTrapAuthFailure trap.")


class _VrrpTrapAuthErrorType_Type(Integer32):
    """Custom type vrrpTrapAuthErrorType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("invalidAuthType", 1),
          ("authTypeMismatch", 2),
          ("authFailure", 3))
    )


_VrrpTrapAuthErrorType_Type.__name__ = "Integer32"
_VrrpTrapAuthErrorType_Object = MibScalar
vrrpTrapAuthErrorType = _VrrpTrapAuthErrorType_Object(
    (1, 3, 6, 1, 2, 1, 68, 1, 6),
    _VrrpTrapAuthErrorType_Type()
)
vrrpTrapAuthErrorType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    vrrpTrapAuthErrorType.setStatus("current")
if mibBuilder.loadTexts:
    vrrpTrapAuthErrorType.setDescription("Potential types of configuration conflicts. Used by vrrpAuthFailure trap.")
_VrrpStatistics_ObjectIdentity = ObjectIdentity
vrrpStatistics = _VrrpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 2)
)
_VrrpRouterChecksumErrors_Type = Counter32
_VrrpRouterChecksumErrors_Object = MibScalar
vrrpRouterChecksumErrors = _VrrpRouterChecksumErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 1),
    _VrrpRouterChecksumErrors_Type()
)
vrrpRouterChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpRouterChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpRouterChecksumErrors.setDescription("The total number of VRRP packets received with an invalid VRRP checksum value.")
_VrrpRouterVersionErrors_Type = Counter32
_VrrpRouterVersionErrors_Object = MibScalar
vrrpRouterVersionErrors = _VrrpRouterVersionErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 2),
    _VrrpRouterVersionErrors_Type()
)
vrrpRouterVersionErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpRouterVersionErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpRouterVersionErrors.setDescription("The total number of VRRP packets received with an unknown or unsupported version number.")
_VrrpRouterVrIdErrors_Type = Counter32
_VrrpRouterVrIdErrors_Object = MibScalar
vrrpRouterVrIdErrors = _VrrpRouterVrIdErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 3),
    _VrrpRouterVrIdErrors_Type()
)
vrrpRouterVrIdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpRouterVrIdErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpRouterVrIdErrors.setDescription("The total number of VRRP packets received with an invalid VRID for this virtual router.")
_VrrpRouterStatsTable_Object = MibTable
vrrpRouterStatsTable = _VrrpRouterStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4)
)
if mibBuilder.loadTexts:
    vrrpRouterStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpRouterStatsTable.setDescription("Table of virtual router statistics.")
_VrrpRouterStatsEntry_Object = MibTableRow
vrrpRouterStatsEntry = _VrrpRouterStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1)
)
if mibBuilder.loadTexts:
    vrrpRouterStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpRouterStatsEntry.setDescription("An entry in the table, containing statistics information about a given virtual router.")
_VrrpStatsBecomeMaster_Type = Counter32
_VrrpStatsBecomeMaster_Object = MibTableColumn
vrrpStatsBecomeMaster = _VrrpStatsBecomeMaster_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 1),
    _VrrpStatsBecomeMaster_Type()
)
vrrpStatsBecomeMaster.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsBecomeMaster.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsBecomeMaster.setDescription("The total number of times that this virtual router's state has transitioned to MASTER.")
_VrrpStatsAdvertiseRcvd_Type = Counter32
_VrrpStatsAdvertiseRcvd_Object = MibTableColumn
vrrpStatsAdvertiseRcvd = _VrrpStatsAdvertiseRcvd_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 2),
    _VrrpStatsAdvertiseRcvd_Type()
)
vrrpStatsAdvertiseRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsAdvertiseRcvd.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsAdvertiseRcvd.setDescription("The total number of VRRP advertisements received by this virtual router.")
_VrrpStatsAdvertiseIntervalErrors_Type = Counter32
_VrrpStatsAdvertiseIntervalErrors_Object = MibTableColumn
vrrpStatsAdvertiseIntervalErrors = _VrrpStatsAdvertiseIntervalErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 3),
    _VrrpStatsAdvertiseIntervalErrors_Type()
)
vrrpStatsAdvertiseIntervalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsAdvertiseIntervalErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsAdvertiseIntervalErrors.setDescription("The total number of VRRP advertisement packets received for which the advertisement interval is different than the one configured for the local virtual router.")
_VrrpStatsAuthFailures_Type = Counter32
_VrrpStatsAuthFailures_Object = MibTableColumn
vrrpStatsAuthFailures = _VrrpStatsAuthFailures_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 4),
    _VrrpStatsAuthFailures_Type()
)
vrrpStatsAuthFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsAuthFailures.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsAuthFailures.setDescription("The total number of VRRP packets received that do not pass the authentication check.")
_VrrpStatsIpTtlErrors_Type = Counter32
_VrrpStatsIpTtlErrors_Object = MibTableColumn
vrrpStatsIpTtlErrors = _VrrpStatsIpTtlErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 5),
    _VrrpStatsIpTtlErrors_Type()
)
vrrpStatsIpTtlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsIpTtlErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsIpTtlErrors.setDescription("The total number of VRRP packets received by the virtual router with IP TTL (Time-To-Live) not equal to 255.")
_VrrpStatsPriorityZeroPktsRcvd_Type = Counter32
_VrrpStatsPriorityZeroPktsRcvd_Object = MibTableColumn
vrrpStatsPriorityZeroPktsRcvd = _VrrpStatsPriorityZeroPktsRcvd_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 6),
    _VrrpStatsPriorityZeroPktsRcvd_Type()
)
vrrpStatsPriorityZeroPktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsPriorityZeroPktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsPriorityZeroPktsRcvd.setDescription("The total number of VRRP packets received by the virtual router with a priority of '0'.")
_VrrpStatsPriorityZeroPktsSent_Type = Counter32
_VrrpStatsPriorityZeroPktsSent_Object = MibTableColumn
vrrpStatsPriorityZeroPktsSent = _VrrpStatsPriorityZeroPktsSent_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 7),
    _VrrpStatsPriorityZeroPktsSent_Type()
)
vrrpStatsPriorityZeroPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsPriorityZeroPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsPriorityZeroPktsSent.setDescription("The total number of VRRP packets sent by the virtual router with a priority of '0'.")
_VrrpStatsInvalidTypePktsRcvd_Type = Counter32
_VrrpStatsInvalidTypePktsRcvd_Object = MibTableColumn
vrrpStatsInvalidTypePktsRcvd = _VrrpStatsInvalidTypePktsRcvd_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 8),
    _VrrpStatsInvalidTypePktsRcvd_Type()
)
vrrpStatsInvalidTypePktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsInvalidTypePktsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsInvalidTypePktsRcvd.setDescription("The number of VRRP packets received by the virtual router with an invalid value in the 'type' field.")
_VrrpStatsAddressListErrors_Type = Counter32
_VrrpStatsAddressListErrors_Object = MibTableColumn
vrrpStatsAddressListErrors = _VrrpStatsAddressListErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 9),
    _VrrpStatsAddressListErrors_Type()
)
vrrpStatsAddressListErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsAddressListErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsAddressListErrors.setDescription("The total number of packets received for which the address list does not match the locally configured list for the virtual router.")
_VrrpStatsInvalidAuthType_Type = Counter32
_VrrpStatsInvalidAuthType_Object = MibTableColumn
vrrpStatsInvalidAuthType = _VrrpStatsInvalidAuthType_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 10),
    _VrrpStatsInvalidAuthType_Type()
)
vrrpStatsInvalidAuthType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsInvalidAuthType.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsInvalidAuthType.setDescription("The total number of packets received with an unknown authentication type.")
_VrrpStatsAuthTypeMismatch_Type = Counter32
_VrrpStatsAuthTypeMismatch_Object = MibTableColumn
vrrpStatsAuthTypeMismatch = _VrrpStatsAuthTypeMismatch_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 11),
    _VrrpStatsAuthTypeMismatch_Type()
)
vrrpStatsAuthTypeMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsAuthTypeMismatch.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsAuthTypeMismatch.setDescription("The total number of packets received with 'Auth Type' not equal to the locally configured authentication method (`vrrpOperAuthType').")
_VrrpStatsPacketLengthErrors_Type = Counter32
_VrrpStatsPacketLengthErrors_Object = MibTableColumn
vrrpStatsPacketLengthErrors = _VrrpStatsPacketLengthErrors_Object(
    (1, 3, 6, 1, 2, 1, 68, 2, 4, 1, 12),
    _VrrpStatsPacketLengthErrors_Type()
)
vrrpStatsPacketLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpStatsPacketLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsPacketLengthErrors.setDescription("The total number of packets received with a packet length less than the length of the VRRP header.")
_VrrpConformance_ObjectIdentity = ObjectIdentity
vrrpConformance = _VrrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 3)
)
_VrrpMIBCompliances_ObjectIdentity = ObjectIdentity
vrrpMIBCompliances = _VrrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 3, 1)
)
_VrrpMIBGroups_ObjectIdentity = ObjectIdentity
vrrpMIBGroups = _VrrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 68, 3, 2)
)
vrrpOperEntry.registerAugmentions(
    ("VRRP-MIB",
     "vrrpRouterStatsEntry")
)
vrrpRouterStatsEntry.setIndexNames(*vrrpOperEntry.getIndexNames())

# Managed Objects groups

vrrpOperGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 68, 3, 2, 1)
)
vrrpOperGroup.setObjects(
      *(("VRRP-MIB", "vrrpNodeVersion"),
        ("VRRP-MIB", "vrrpNotificationCntl"),
        ("VRRP-MIB", "vrrpOperVirtualMacAddr"),
        ("VRRP-MIB", "vrrpOperState"),
        ("VRRP-MIB", "vrrpOperAdminState"),
        ("VRRP-MIB", "vrrpOperPriority"),
        ("VRRP-MIB", "vrrpOperIpAddrCount"),
        ("VRRP-MIB", "vrrpOperMasterIpAddr"),
        ("VRRP-MIB", "vrrpOperPrimaryIpAddr"),
        ("VRRP-MIB", "vrrpOperAuthType"),
        ("VRRP-MIB", "vrrpOperAuthKey"),
        ("VRRP-MIB", "vrrpOperAdvertisementInterval"),
        ("VRRP-MIB", "vrrpOperPreemptMode"),
        ("VRRP-MIB", "vrrpOperVirtualRouterUpTime"),
        ("VRRP-MIB", "vrrpOperProtocol"),
        ("VRRP-MIB", "vrrpOperRowStatus"),
        ("VRRP-MIB", "vrrpAssoIpAddrRowStatus"))
)
if mibBuilder.loadTexts:
    vrrpOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpOperGroup.setDescription("Conformance group for VRRP operations.")

vrrpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 68, 3, 2, 2)
)
vrrpStatsGroup.setObjects(
      *(("VRRP-MIB", "vrrpRouterChecksumErrors"),
        ("VRRP-MIB", "vrrpRouterVersionErrors"),
        ("VRRP-MIB", "vrrpRouterVrIdErrors"),
        ("VRRP-MIB", "vrrpStatsBecomeMaster"),
        ("VRRP-MIB", "vrrpStatsAdvertiseRcvd"),
        ("VRRP-MIB", "vrrpStatsAdvertiseIntervalErrors"),
        ("VRRP-MIB", "vrrpStatsAuthFailures"),
        ("VRRP-MIB", "vrrpStatsIpTtlErrors"),
        ("VRRP-MIB", "vrrpStatsPriorityZeroPktsRcvd"),
        ("VRRP-MIB", "vrrpStatsPriorityZeroPktsSent"),
        ("VRRP-MIB", "vrrpStatsInvalidTypePktsRcvd"),
        ("VRRP-MIB", "vrrpStatsAddressListErrors"),
        ("VRRP-MIB", "vrrpStatsInvalidAuthType"),
        ("VRRP-MIB", "vrrpStatsAuthTypeMismatch"),
        ("VRRP-MIB", "vrrpStatsPacketLengthErrors"))
)
if mibBuilder.loadTexts:
    vrrpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpStatsGroup.setDescription("Conformance group for VRRP statistics.")

vrrpTrapGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 68, 3, 2, 3)
)
vrrpTrapGroup.setObjects(
      *(("VRRP-MIB", "vrrpTrapPacketSrc"),
        ("VRRP-MIB", "vrrpTrapAuthErrorType"))
)
if mibBuilder.loadTexts:
    vrrpTrapGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpTrapGroup.setDescription("Conformance group for objects contained in VRRP notifications.")


# Notification objects

vrrpTrapNewMaster = NotificationType(
    (1, 3, 6, 1, 2, 1, 68, 0, 1)
)
vrrpTrapNewMaster.setObjects(
    ("VRRP-MIB", "vrrpOperMasterIpAddr")
)
if mibBuilder.loadTexts:
    vrrpTrapNewMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpTrapNewMaster.setDescription("The newMaster trap indicates that the sending agent has transitioned to 'Master' state.")

vrrpTrapAuthFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 68, 0, 2)
)
vrrpTrapAuthFailure.setObjects(
      *(("VRRP-MIB", "vrrpTrapPacketSrc"),
        ("VRRP-MIB", "vrrpTrapAuthErrorType"))
)
if mibBuilder.loadTexts:
    vrrpTrapAuthFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpTrapAuthFailure.setDescription("A vrrpAuthFailure trap signifies that a packet has been received from a router whose authentication key or authentication type conflicts with this router's authentication key or authentication type. Implementation of this trap is optional.")


# Notifications groups

vrrpNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 68, 3, 2, 4)
)
vrrpNotificationGroup.setObjects(
      *(("VRRP-MIB", "vrrpTrapNewMaster"),
        ("VRRP-MIB", "vrrpTrapAuthFailure"))
)
if mibBuilder.loadTexts:
    vrrpNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpNotificationGroup.setDescription("The VRRP MIB Notification Group.")


# Agent capabilities


# Module compliance

vrrpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 68, 3, 1, 1)
)
vrrpMIBCompliance.setObjects(
      *(("VRRP-MIB", "vrrpOperGroup"),
        ("VRRP-MIB", "vrrpStatsGroup"))
)
if mibBuilder.loadTexts:
    vrrpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpMIBCompliance.setDescription("The core compliance statement for all VRRP implementations.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "VRRP-MIB",
    **{"VrId": VrId,
       "vrrpMIB": vrrpMIB,
       "vrrpNotifications": vrrpNotifications,
       "vrrpTrapNewMaster": vrrpTrapNewMaster,
       "vrrpTrapAuthFailure": vrrpTrapAuthFailure,
       "vrrpOperations": vrrpOperations,
       "vrrpNodeVersion": vrrpNodeVersion,
       "vrrpNotificationCntl": vrrpNotificationCntl,
       "vrrpOperTable": vrrpOperTable,
       "vrrpOperEntry": vrrpOperEntry,
       "vrrpOperVrId": vrrpOperVrId,
       "vrrpOperVirtualMacAddr": vrrpOperVirtualMacAddr,
       "vrrpOperState": vrrpOperState,
       "vrrpOperAdminState": vrrpOperAdminState,
       "vrrpOperPriority": vrrpOperPriority,
       "vrrpOperIpAddrCount": vrrpOperIpAddrCount,
       "vrrpOperMasterIpAddr": vrrpOperMasterIpAddr,
       "vrrpOperPrimaryIpAddr": vrrpOperPrimaryIpAddr,
       "vrrpOperAuthType": vrrpOperAuthType,
       "vrrpOperAuthKey": vrrpOperAuthKey,
       "vrrpOperAdvertisementInterval": vrrpOperAdvertisementInterval,
       "vrrpOperPreemptMode": vrrpOperPreemptMode,
       "vrrpOperVirtualRouterUpTime": vrrpOperVirtualRouterUpTime,
       "vrrpOperProtocol": vrrpOperProtocol,
       "vrrpOperRowStatus": vrrpOperRowStatus,
       "vrrpAssoIpAddrTable": vrrpAssoIpAddrTable,
       "vrrpAssoIpAddrEntry": vrrpAssoIpAddrEntry,
       "vrrpAssoIpAddr": vrrpAssoIpAddr,
       "vrrpAssoIpAddrRowStatus": vrrpAssoIpAddrRowStatus,
       "vrrpTrapPacketSrc": vrrpTrapPacketSrc,
       "vrrpTrapAuthErrorType": vrrpTrapAuthErrorType,
       "vrrpStatistics": vrrpStatistics,
       "vrrpRouterChecksumErrors": vrrpRouterChecksumErrors,
       "vrrpRouterVersionErrors": vrrpRouterVersionErrors,
       "vrrpRouterVrIdErrors": vrrpRouterVrIdErrors,
       "vrrpRouterStatsTable": vrrpRouterStatsTable,
       "vrrpRouterStatsEntry": vrrpRouterStatsEntry,
       "vrrpStatsBecomeMaster": vrrpStatsBecomeMaster,
       "vrrpStatsAdvertiseRcvd": vrrpStatsAdvertiseRcvd,
       "vrrpStatsAdvertiseIntervalErrors": vrrpStatsAdvertiseIntervalErrors,
       "vrrpStatsAuthFailures": vrrpStatsAuthFailures,
       "vrrpStatsIpTtlErrors": vrrpStatsIpTtlErrors,
       "vrrpStatsPriorityZeroPktsRcvd": vrrpStatsPriorityZeroPktsRcvd,
       "vrrpStatsPriorityZeroPktsSent": vrrpStatsPriorityZeroPktsSent,
       "vrrpStatsInvalidTypePktsRcvd": vrrpStatsInvalidTypePktsRcvd,
       "vrrpStatsAddressListErrors": vrrpStatsAddressListErrors,
       "vrrpStatsInvalidAuthType": vrrpStatsInvalidAuthType,
       "vrrpStatsAuthTypeMismatch": vrrpStatsAuthTypeMismatch,
       "vrrpStatsPacketLengthErrors": vrrpStatsPacketLengthErrors,
       "vrrpConformance": vrrpConformance,
       "vrrpMIBCompliances": vrrpMIBCompliances,
       "vrrpMIBCompliance": vrrpMIBCompliance,
       "vrrpMIBGroups": vrrpMIBGroups,
       "vrrpOperGroup": vrrpOperGroup,
       "vrrpStatsGroup": vrrpStatsGroup,
       "vrrpTrapGroup": vrrpTrapGroup,
       "vrrpNotificationGroup": vrrpNotificationGroup}
)
