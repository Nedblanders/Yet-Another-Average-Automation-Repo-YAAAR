# SNMP MIB module (CISCO-IETF-VRRP-07-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VRRP-07-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:35 2026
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
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVrrp07MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143)
)
if mibBuilder.loadTexts:
    ciscoVrrp07MIB.setRevisions(
        ("2010-02-23 00:00",
         "2009-03-10 00:00",
         "2000-03-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVrrp07MIB.setLastUpdated("201002230000Z")
if mibBuilder.loadTexts:
    ciscoVrrp07MIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoVrrp07MIB.setContactInfo("Cisco Systems, Inc. Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vrrp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVrrp07MIB.setDescription("This MIB describes objects used for managing Virtual Router Redundancy Protocol version 3 (VRRPv3) for IPv4 and IPv6. This MIB supports VRRP for IPv4 and IPv6 protocols simultaneously running on a given interface of a router. Copyright (C) The Internet Society (2009).")


# Types definitions


# TEXTUAL-CONVENTIONS



class C07VrId(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "A number which, along with IP version and interface index (IfIndex), serves to uniquely identify a virtual router on a given VRRP router. There is no relationship between VrId value used on a IPv4 interface and VrId value used on IPv6 interface. It is legal to use same VrId value on IPv4 and IPv6 interfaces."


# MIB Managed Objects in the order of their OIDs

_C07vrrpNotifications_ObjectIdentity = ObjectIdentity
c07vrrpNotifications = _C07vrrpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 0)
)
_C07vrrpOperations_ObjectIdentity = ObjectIdentity
c07vrrpOperations = _C07vrrpOperations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1)
)
_C07vrrpNodeVersion_Type = Integer32
_C07vrrpNodeVersion_Object = MibScalar
c07vrrpNodeVersion = _C07vrrpNodeVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 1),
    _C07vrrpNodeVersion_Type()
)
c07vrrpNodeVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpNodeVersion.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpNodeVersion.setDescription("This value identifies the particular version of the VRRP supported by this node. This object is deprecated in the IP Version Independent MIB.")


class _C07vrrpNotificationCntl_Type(Integer32):
    """Custom type c07vrrpNotificationCntl based on Integer32"""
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


_C07vrrpNotificationCntl_Type.__name__ = "Integer32"
_C07vrrpNotificationCntl_Object = MibScalar
c07vrrpNotificationCntl = _C07vrrpNotificationCntl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 2),
    _C07vrrpNotificationCntl_Type()
)
c07vrrpNotificationCntl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    c07vrrpNotificationCntl.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpNotificationCntl.setDescription("Indicates whether the VRRP-enabled router will generate SNMP notifications for events defined in this MIB. 'Enabled' results in SNMP notifications; 'disabled', no notifications are sent.")
_C07vrrpOperTable_Object = MibTable
c07vrrpOperTable = _C07vrrpOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3)
)
if mibBuilder.loadTexts:
    c07vrrpOperTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperTable.setDescription("Operations table for a VRRP router which consists of a sequence (i.e., one or more conceptual rows) of 'vrrpOperEntry' items. This table has been deprecated as a new IP version neutral 'vrrpOperationsTable' has been added.")
_C07vrrpOperEntry_Object = MibTableRow
c07vrrpOperEntry = _C07vrrpOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1)
)
c07vrrpOperEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperVrId"),
)
if mibBuilder.loadTexts:
    c07vrrpOperEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperEntry.setDescription("An entry in the vrrpOperTable containing the operational characteristics of a virtual router. On a VRRP router, a given virtual router is identified by a combination of the IF index and VRID. Rows in the table cannot be modified unless the value of `vrrpOperAdminState' is `disabled' and the `vrrpOperState' has transitioned to `initialize'. This object is deprecated in favor of the IP Version independent object, vrrpOperationsEntry")
_C07vrrpOperVrId_Type = C07VrId
_C07vrrpOperVrId_Object = MibTableColumn
c07vrrpOperVrId = _C07vrrpOperVrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 1),
    _C07vrrpOperVrId_Type()
)
c07vrrpOperVrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    c07vrrpOperVrId.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperVrId.setDescription("This object contains the Virtual Router Identifier (VRID). This object is deprecated in favor of the IP Version independent object, vrrpOperationsVrId")
_C07vrrpOperVirtualMacAddr_Type = MacAddress
_C07vrrpOperVirtualMacAddr_Object = MibTableColumn
c07vrrpOperVirtualMacAddr = _C07vrrpOperVirtualMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 2),
    _C07vrrpOperVirtualMacAddr_Type()
)
c07vrrpOperVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperVirtualMacAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperVirtualMacAddr.setDescription("The virtual MAC address of the virtual router. Although this object can be derived from the 'vrrpOperVrId' object, it is defined so that it is easily obtainable by a management application and can be included in VRRP-related SNMP traps. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsVirtualMacAddr.")


class _C07vrrpOperState_Type(Integer32):
    """Custom type c07vrrpOperState based on Integer32"""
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


_C07vrrpOperState_Type.__name__ = "Integer32"
_C07vrrpOperState_Object = MibTableColumn
c07vrrpOperState = _C07vrrpOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 3),
    _C07vrrpOperState_Type()
)
c07vrrpOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperState.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperState.setDescription("The current state of the virtual router. This object has three defined values: - `initialize', which indicates that all the virtual router is waiting for a startup event. - `backup', which indicates the virtual router is monitoring the availability of the master router. - `master', which indicates that the virtual router is forwarding packets for IP addresses that are associated with this router. Setting the `vrrpOperAdminState' object (below) initiates transitions in the value of this object. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsState.")


class _C07vrrpOperAdminState_Type(Integer32):
    """Custom type c07vrrpOperAdminState based on Integer32"""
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


_C07vrrpOperAdminState_Type.__name__ = "Integer32"
_C07vrrpOperAdminState_Object = MibTableColumn
c07vrrpOperAdminState = _C07vrrpOperAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 4),
    _C07vrrpOperAdminState_Type()
)
c07vrrpOperAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperAdminState.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperAdminState.setDescription("This object will enable/disable the virtual router function. Setting the value to `up', will transition the state of the virtual router from `initialize' to `backup' or `master', depending on the value of `vrrpOperPriority'. Setting the value to `down', will transition the router from `master' or `backup' to `initialize'. State transitions may not be immediate; they sometimes depend on other factors, such as the interface (IF) state. The `vrrpOperAdminState' object must be set to `down' prior to modifying the other read-create objects in the conceptual row. The value of the `vrrpOperRowStatus' object (below) must be `active', signifying that the conceptual row is valid (i.e., the objects are correctly set), in order for this object to be set to `up'. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsState.")


class _C07vrrpOperPriority_Type(Integer32):
    """Custom type c07vrrpOperPriority based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_C07vrrpOperPriority_Type.__name__ = "Integer32"
_C07vrrpOperPriority_Object = MibTableColumn
c07vrrpOperPriority = _C07vrrpOperPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 5),
    _C07vrrpOperPriority_Type()
)
c07vrrpOperPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperPriority.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperPriority.setDescription("This object specifies the priority to be used for the virtual router master election process. Higher values imply higher priority. A priority of '0', although not settable, is sent by the master router to indicate that this router has ceased to participate in VRRP and a backup virtual router should transition to become a new master. A priority of 255 is used for the router that owns the associated IP address(es). This object is deprecated in favor of the IP Version Independent object, vrrpOperationsPriority.")


class _C07vrrpOperIpAddrCount_Type(Integer32):
    """Custom type c07vrrpOperIpAddrCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_C07vrrpOperIpAddrCount_Type.__name__ = "Integer32"
_C07vrrpOperIpAddrCount_Object = MibTableColumn
c07vrrpOperIpAddrCount = _C07vrrpOperIpAddrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 6),
    _C07vrrpOperIpAddrCount_Type()
)
c07vrrpOperIpAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperIpAddrCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperIpAddrCount.setDescription("The number of IP addresses that are associated with this virtual router. This number is equal to the number of rows in the vrrpAssoIpAddrTable that correspond to a given IF index/VRID pair. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsAddrCount.")
_C07vrrpOperMasterIpAddr_Type = IpAddress
_C07vrrpOperMasterIpAddr_Object = MibTableColumn
c07vrrpOperMasterIpAddr = _C07vrrpOperMasterIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 7),
    _C07vrrpOperMasterIpAddr_Type()
)
c07vrrpOperMasterIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperMasterIpAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperMasterIpAddr.setDescription("The master router's real (primary) IP address. This is the IP address listed as the source in VRRP advertisement last received by this virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsMasterIpAddr.")


class _C07vrrpOperPrimaryIpAddr_Type(IpAddress):
    """Custom type c07vrrpOperPrimaryIpAddr based on IpAddress"""
    defaultHexValue = "00000000"


_C07vrrpOperPrimaryIpAddr_Type.__name__ = "IpAddress"
_C07vrrpOperPrimaryIpAddr_Object = MibTableColumn
c07vrrpOperPrimaryIpAddr = _C07vrrpOperPrimaryIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 8),
    _C07vrrpOperPrimaryIpAddr_Type()
)
c07vrrpOperPrimaryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperPrimaryIpAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperPrimaryIpAddr.setDescription("In the case where there is more than one IP address for a given `ifIndex', this object is used to specify the IP address that will become the `vrrpOperMasterIpAddr', should the virtual router transition from backup to master. If this object is set to 0.0.0.0, the IP address which is numerically lowest (of all the associated IP address for the interface) will be selected. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsPrimaryIpAddr.")


class _C07vrrpOperAuthType_Type(Integer32):
    """Custom type c07vrrpOperAuthType based on Integer32"""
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


_C07vrrpOperAuthType_Type.__name__ = "Integer32"
_C07vrrpOperAuthType_Object = MibTableColumn
c07vrrpOperAuthType = _C07vrrpOperAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 9),
    _C07vrrpOperAuthType_Type()
)
c07vrrpOperAuthType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperAuthType.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperAuthType.setDescription("Authentication type used for VRRP protocol exchanges between virtual routers. This value of this object is the same for a given ifIndex. New enumerations to this list can only be added via a new RFC on the standards track. This object is deprecated in the IP Version MIB.")


class _C07vrrpOperAuthKey_Type(OctetString):
    """Custom type c07vrrpOperAuthKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_C07vrrpOperAuthKey_Type.__name__ = "OctetString"
_C07vrrpOperAuthKey_Object = MibTableColumn
c07vrrpOperAuthKey = _C07vrrpOperAuthKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 10),
    _C07vrrpOperAuthKey_Type()
)
c07vrrpOperAuthKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperAuthKey.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperAuthKey.setDescription("The Authentication Key. This object is set according to the value of the 'vrrpOperAuthType' object ('simpleTextPassword' or 'ipAuthenticationHeader'). If the length of the value is less than 16 octets, the agent will left adjust and zero fill to 16 octets. The value of this object is the same for a given ifIndex. When read, vrrpOperAuthKey always returns an Octet String of length zero. This object is deprecated in the IP Version MIB.")


class _C07vrrpOperAdvertisementInterval_Type(Integer32):
    """Custom type c07vrrpOperAdvertisementInterval based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_C07vrrpOperAdvertisementInterval_Type.__name__ = "Integer32"
_C07vrrpOperAdvertisementInterval_Object = MibTableColumn
c07vrrpOperAdvertisementInterval = _C07vrrpOperAdvertisementInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 11),
    _C07vrrpOperAdvertisementInterval_Type()
)
c07vrrpOperAdvertisementInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperAdvertisementInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperAdvertisementInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    c07vrrpOperAdvertisementInterval.setDescription("The time interval, in seconds, between sending advertisement messages. Only the master router sends VRRP advertisements. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsAdvInterval.")


class _C07vrrpOperPreemptMode_Type(TruthValue):
    """Custom type c07vrrpOperPreemptMode based on TruthValue"""
    defaultValue = 1


_C07vrrpOperPreemptMode_Type.__name__ = "TruthValue"
_C07vrrpOperPreemptMode_Object = MibTableColumn
c07vrrpOperPreemptMode = _C07vrrpOperPreemptMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 12),
    _C07vrrpOperPreemptMode_Type()
)
c07vrrpOperPreemptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperPreemptMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperPreemptMode.setDescription("Controls whether a higher priority virtual router will preempt a lower priority master. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsPreemptMode.")
_C07vrrpOperVirtualRouterUpTime_Type = TimeStamp
_C07vrrpOperVirtualRouterUpTime_Object = MibTableColumn
c07vrrpOperVirtualRouterUpTime = _C07vrrpOperVirtualRouterUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 13),
    _C07vrrpOperVirtualRouterUpTime_Type()
)
c07vrrpOperVirtualRouterUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperVirtualRouterUpTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperVirtualRouterUpTime.setDescription("This is the value of the `sysUpTime' object when this virtual router (i.e., the `vrrpOperState') transitioned out of `initialized'. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsUpTime.")


class _C07vrrpOperProtocol_Type(Integer32):
    """Custom type c07vrrpOperProtocol based on Integer32"""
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


_C07vrrpOperProtocol_Type.__name__ = "Integer32"
_C07vrrpOperProtocol_Object = MibTableColumn
c07vrrpOperProtocol = _C07vrrpOperProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 14),
    _C07vrrpOperProtocol_Type()
)
c07vrrpOperProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperProtocol.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperProtocol.setDescription("The particular protocol being controlled by this Virtual Router. New enumerations to this list can only be added via a new RFC on the standards track. This object is deprecated in the IP Version Independent MIB.")
_C07vrrpOperRowStatus_Type = RowStatus
_C07vrrpOperRowStatus_Object = MibTableColumn
c07vrrpOperRowStatus = _C07vrrpOperRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 3, 1, 15),
    _C07vrrpOperRowStatus_Type()
)
c07vrrpOperRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperRowStatus.setDescription("The row status variable, used in accordance to installation and removal conventions for conceptual rows. The rowstatus of a currently active row in the vrrpOperTable is constrained by the operational state of the corresponding virtual router. When `vrrpOperRowStatus' is set to active(1), no other objects in the conceptual row, with the exception of `vrrpOperAdminState', can be modified. Prior to setting the `vrrpOperRowStatus' object from `active' to a different value, the `vrrpOperAdminState' object must be set to `down' and the `vrrpOperState' object be transitioned to `initialize'. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the `vrrpOperRowStatus' column will be read as notReady(3). In particular, a newly created row cannot be made active(1) until (minimally) the corresponding instance of `vrrpOperVrId' has been set and there is at least one active row in the `vrrpAssoIpAddrTable' defining an associated IP address for the virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpOperationsRowStatus.")
_C07vrrpAssoIpAddrTable_Object = MibTable
c07vrrpAssoIpAddrTable = _C07vrrpAssoIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 4)
)
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrTable.setDescription("The table of addresses associated with this virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpAssociatedIpAddrTable.")
_C07vrrpAssoIpAddrEntry_Object = MibTableRow
c07vrrpAssoIpAddrEntry = _C07vrrpAssoIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 4, 1)
)
c07vrrpAssoIpAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperVrId"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpAssoIpAddr"),
)
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrEntry.setDescription("An entry in the table contains an IP address that is associated with a virtual router. The number of rows for a given ifIndex and VrId will equal the number of IP addresses associated (e.g., backed up) by the virtual router (equivalent to 'vrrpOperIpAddrCount'). Rows in the table cannot be modified unless the value of `vrrpOperAdminState' is `disabled' and the `vrrpOperState' has transitioned to `initialize'. This object is deprecated in favor of the IP Version Independent object, vrrpAssociatedIpAddrEntry.")
_C07vrrpAssoIpAddr_Type = IpAddress
_C07vrrpAssoIpAddr_Object = MibTableColumn
c07vrrpAssoIpAddr = _C07vrrpAssoIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 4, 1, 1),
    _C07vrrpAssoIpAddr_Type()
)
c07vrrpAssoIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddr.setDescription("The assigned IP addresses that a virtual router is responsible for backing up. This object is deprecated in favor of the IP Version Independent object, vrrpAssociatedIpAddr.")
_C07vrrpAssoIpAddrRowStatus_Type = RowStatus
_C07vrrpAssoIpAddrRowStatus_Object = MibTableColumn
c07vrrpAssoIpAddrRowStatus = _C07vrrpAssoIpAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 4, 1, 2),
    _C07vrrpAssoIpAddrRowStatus_Type()
)
c07vrrpAssoIpAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpAssoIpAddrRowStatus.setDescription("The row status variable, used according to installation and removal conventions for conceptual rows. Setting this object to active(1) or createAndGo(4) results in the addition of an associated address for a virtual router. Destroying the entry or setting it to notInService(2) removes the associated address from the virtual router. The use of other values is implementation-dependent. This object is deprecated in favor of the IP Version Independent object, vrrpAssociatedIpAddrRowStatus.")
_C07vrrpTrapPacketSrc_Type = IpAddress
_C07vrrpTrapPacketSrc_Object = MibScalar
c07vrrpTrapPacketSrc = _C07vrrpTrapPacketSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 5),
    _C07vrrpTrapPacketSrc_Type()
)
c07vrrpTrapPacketSrc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    c07vrrpTrapPacketSrc.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpTrapPacketSrc.setDescription("The IP address of an inbound VRRP packet. Used by vrrpTrapAuthFailure trap. This object is deprecated in the IP Version MIB.")


class _C07vrrpTrapAuthErrorType_Type(Integer32):
    """Custom type c07vrrpTrapAuthErrorType based on Integer32"""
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


_C07vrrpTrapAuthErrorType_Type.__name__ = "Integer32"
_C07vrrpTrapAuthErrorType_Object = MibScalar
c07vrrpTrapAuthErrorType = _C07vrrpTrapAuthErrorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 6),
    _C07vrrpTrapAuthErrorType_Type()
)
c07vrrpTrapAuthErrorType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    c07vrrpTrapAuthErrorType.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpTrapAuthErrorType.setDescription("Potential types of configuration conflicts. Used by vrrpAuthFailure trap. This object is deprecated in the IP Version MIB.")
_C07vrrpOperationsTable_Object = MibTable
c07vrrpOperationsTable = _C07vrrpOperationsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7)
)
if mibBuilder.loadTexts:
    c07vrrpOperationsTable.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsTable.setDescription("Unified Operations table for a VRRP router which consists of a sequence (i.e., one or more conceptual rows) of 'vrrpOperationsEntry' items which describe the operational characteristics of a virtual router.")
_C07vrrpOperationsEntry_Object = MibTableRow
c07vrrpOperationsEntry = _C07vrrpOperationsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1)
)
c07vrrpOperationsEntry.setIndexNames(
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsInetAddrType"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsVrId"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    c07vrrpOperationsEntry.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsEntry.setDescription("An entry in the vrrpOperationsTable containing the operational characteristics of a virtual router. On a VRRP router, a given virtual router is identified by a combination of the IP version, VRID and ifIndex. ifIndex represents a physical interface of the router. Note that rows in this table can be distinguished on a multi-stacked device running VRRP over IPv4 and IPv6 on the same physical interface. Rows in the table cannot be modified unless the value of 'vrrpOperationsState' has transitioned to 'initialize'")
_C07vrrpOperationsInetAddrType_Type = InetAddressType
_C07vrrpOperationsInetAddrType_Object = MibTableColumn
c07vrrpOperationsInetAddrType = _C07vrrpOperationsInetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 1),
    _C07vrrpOperationsInetAddrType_Type()
)
c07vrrpOperationsInetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    c07vrrpOperationsInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsInetAddrType.setReference("RFC 4001")
if mibBuilder.loadTexts:
    c07vrrpOperationsInetAddrType.setDescription("The IP address type of C07VrrpOperationsEntry. This value applies to both vrrpOperationsMasterIpAddr and vrrpOperationsPrimaryIpAddr.")
_C07vrrpOperationsVrId_Type = C07VrId
_C07vrrpOperationsVrId_Object = MibTableColumn
c07vrrpOperationsVrId = _C07vrrpOperationsVrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 2),
    _C07vrrpOperationsVrId_Type()
)
c07vrrpOperationsVrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    c07vrrpOperationsVrId.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsVrId.setReference("RFC 4001")
if mibBuilder.loadTexts:
    c07vrrpOperationsVrId.setDescription("This object contains the Virtual Router Identifier (VRID).")
_C07vrrpOperationsVirtualMacAddr_Type = MacAddress
_C07vrrpOperationsVirtualMacAddr_Object = MibTableColumn
c07vrrpOperationsVirtualMacAddr = _C07vrrpOperationsVirtualMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 3),
    _C07vrrpOperationsVirtualMacAddr_Type()
)
c07vrrpOperationsVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperationsVirtualMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsVirtualMacAddr.setReference("STD 58 RFC 2578")
if mibBuilder.loadTexts:
    c07vrrpOperationsVirtualMacAddr.setDescription("The virtual MAC address of the virtual router. Although this object can be derived from the 'vrrpOperationsVrId' object, it is defined so that it is easily obtainable by a management application and can be included in VRRP-related SNMP notifications.")


class _C07vrrpOperationsState_Type(Integer32):
    """Custom type c07vrrpOperationsState based on Integer32"""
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


_C07vrrpOperationsState_Type.__name__ = "Integer32"
_C07vrrpOperationsState_Object = MibTableColumn
c07vrrpOperationsState = _C07vrrpOperationsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 4),
    _C07vrrpOperationsState_Type()
)
c07vrrpOperationsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperationsState.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsState.setReference("RFC xxxx")
if mibBuilder.loadTexts:
    c07vrrpOperationsState.setDescription("The current state of the virtual router. This object has three defined values: - `initialize', which indicates that the virtual router is waiting for a startup event. - `backup', which indicates the virtual router is monitoring the availability of the master router. - `master', which indicates that the virtual router is forwarding packets for IP addresses that are associated with this router.")


class _C07vrrpOperationsPriority_Type(Unsigned32):
    """Custom type c07vrrpOperationsPriority based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_C07vrrpOperationsPriority_Type.__name__ = "Unsigned32"
_C07vrrpOperationsPriority_Object = MibTableColumn
c07vrrpOperationsPriority = _C07vrrpOperationsPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 5),
    _C07vrrpOperationsPriority_Type()
)
c07vrrpOperationsPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsPriority.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsPriority.setReference("RFC xxxx section 6.1")
if mibBuilder.loadTexts:
    c07vrrpOperationsPriority.setDescription("This object specifies the priority to be used for the virtual router master election process. Higher values imply higher priority. A priority of '0', although not settable, is sent by the master router to indicate that this router has ceased to participate in VRRP and a backup virtual router should transition to become a new master. A priority of 255 is used for the router that owns the associated IP address(es) for VRRP over IPv4 and hence not settable. A 'badValue(3)' should be returned when a user tries to set 0 or 255 for this object.")


class _C07vrrpOperationsAddrCount_Type(Integer32):
    """Custom type c07vrrpOperationsAddrCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_C07vrrpOperationsAddrCount_Type.__name__ = "Integer32"
_C07vrrpOperationsAddrCount_Object = MibTableColumn
c07vrrpOperationsAddrCount = _C07vrrpOperationsAddrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 6),
    _C07vrrpOperationsAddrCount_Type()
)
c07vrrpOperationsAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperationsAddrCount.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsAddrCount.setReference("RFC xxxx Section 6.1")
if mibBuilder.loadTexts:
    c07vrrpOperationsAddrCount.setDescription("The number of IP addresses that are associated with this virtual router. This number is equal to the number of rows in the vrrpAssociatedAddrTable that correspond to a given IP version/VRID/ifIndex.")
_C07vrrpOperationsMasterIpAddr_Type = InetAddress
_C07vrrpOperationsMasterIpAddr_Object = MibTableColumn
c07vrrpOperationsMasterIpAddr = _C07vrrpOperationsMasterIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 7),
    _C07vrrpOperationsMasterIpAddr_Type()
)
c07vrrpOperationsMasterIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperationsMasterIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsMasterIpAddr.setReference("RFC xxxx")
if mibBuilder.loadTexts:
    c07vrrpOperationsMasterIpAddr.setDescription("The master router's real IP address. Master router would set this address to vrrpOperationsPrimaryIpAddr while transitioning to master state. For backup routers, this is the IP address listed as the source in VRRP advertisement last received by this virtual router.")
_C07vrrpOperationsPrimaryIpAddr_Type = InetAddress
_C07vrrpOperationsPrimaryIpAddr_Object = MibTableColumn
c07vrrpOperationsPrimaryIpAddr = _C07vrrpOperationsPrimaryIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 8),
    _C07vrrpOperationsPrimaryIpAddr_Type()
)
c07vrrpOperationsPrimaryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsPrimaryIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsPrimaryIpAddr.setDescription("In the case where there are more than one IP Address (associated IP addresses) for a given `ifIndex', this object is used to specify the IP address that will become the vrrpOperationsMasterIpAddr', should the virtual router transition from backup state to master.")


class _C07vrrpOperationsAdvInterval_Type(TimeInterval):
    """Custom type c07vrrpOperationsAdvInterval based on TimeInterval"""
    defaultValue = 100

    subtypeSpec = TimeInterval.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_C07vrrpOperationsAdvInterval_Type.__name__ = "TimeInterval"
_C07vrrpOperationsAdvInterval_Object = MibTableColumn
c07vrrpOperationsAdvInterval = _C07vrrpOperationsAdvInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 9),
    _C07vrrpOperationsAdvInterval_Type()
)
c07vrrpOperationsAdvInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsAdvInterval.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsAdvInterval.setUnits("centiseconds")
if mibBuilder.loadTexts:
    c07vrrpOperationsAdvInterval.setReference("RFC xxxx section 6.1")
if mibBuilder.loadTexts:
    c07vrrpOperationsAdvInterval.setDescription("The time interval, in centiseconds, between sending advertisement messages. Only the master router sends VRRP advertisements.")


class _C07vrrpOperationsPreemptMode_Type(TruthValue):
    """Custom type c07vrrpOperationsPreemptMode based on TruthValue"""
    defaultValue = 1


_C07vrrpOperationsPreemptMode_Type.__name__ = "TruthValue"
_C07vrrpOperationsPreemptMode_Object = MibTableColumn
c07vrrpOperationsPreemptMode = _C07vrrpOperationsPreemptMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 10),
    _C07vrrpOperationsPreemptMode_Type()
)
c07vrrpOperationsPreemptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsPreemptMode.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsPreemptMode.setReference("RFC xxxx section 6.1")
if mibBuilder.loadTexts:
    c07vrrpOperationsPreemptMode.setDescription("Controls whether a higher priority virtual router will preempt a lower priority master.")


class _C07vrrpOperationsAcceptMode_Type(TruthValue):
    """Custom type c07vrrpOperationsAcceptMode based on TruthValue"""
    defaultValue = 2


_C07vrrpOperationsAcceptMode_Type.__name__ = "TruthValue"
_C07vrrpOperationsAcceptMode_Object = MibTableColumn
c07vrrpOperationsAcceptMode = _C07vrrpOperationsAcceptMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 11),
    _C07vrrpOperationsAcceptMode_Type()
)
c07vrrpOperationsAcceptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsAcceptMode.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsAcceptMode.setDescription("Controls whether a virtual router in Master state will accept packets addressed to the address owner's IPv6 address as its own if it is not the IPv6 address owner. Default is False. This object is not relevant for rows representing VRRP over IPv4 and should be set to false.")
_C07vrrpOperationsUpTime_Type = TimeStamp
_C07vrrpOperationsUpTime_Object = MibTableColumn
c07vrrpOperationsUpTime = _C07vrrpOperationsUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 12),
    _C07vrrpOperationsUpTime_Type()
)
c07vrrpOperationsUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpOperationsUpTime.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsUpTime.setReference("RFC 3768 section 6.1")
if mibBuilder.loadTexts:
    c07vrrpOperationsUpTime.setDescription("This is the value of the `sysUpTime' object when this virtual router (i.e., the `vrrpOperationsState') transitioned out of `initialized'.")


class _C07vrrpOperationsStorageType_Type(StorageType):
    """Custom type c07vrrpOperationsStorageType based on StorageType"""
    defaultValue = 3


_C07vrrpOperationsStorageType_Type.__name__ = "StorageType"
_C07vrrpOperationsStorageType_Object = MibTableColumn
c07vrrpOperationsStorageType = _C07vrrpOperationsStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 13),
    _C07vrrpOperationsStorageType_Type()
)
c07vrrpOperationsStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsStorageType.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsStorageType.setReference("RFC4181 section 4.6.4")
if mibBuilder.loadTexts:
    c07vrrpOperationsStorageType.setDescription("The storage type for this conceptual row. Write access is not required. It is optional to support nonVolatile StorageType enumeration.")
_C07vrrpOperationsRowStatus_Type = RowStatus
_C07vrrpOperationsRowStatus_Object = MibTableColumn
c07vrrpOperationsRowStatus = _C07vrrpOperationsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 7, 1, 14),
    _C07vrrpOperationsRowStatus_Type()
)
c07vrrpOperationsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpOperationsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsRowStatus.setDescription("The RowStatus variable should be used in accordance to installation and removal conventions for conceptual rows. When `vrrpOperationsRowStatus' is set to active(1), no other objects in the conceptual row can be modified. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the Corresponding instance of the `vrrpOperationsRowStatus' column will be read as notReady(3). In particular, a newly created row cannot be made active(1) until (minimally) the corresponding instance of vrrpOperationsInetAddrType, vrrpOperationsVrId and vrrpOperationsPrimaryIpAddr has been set and there is at least one active row in the `vrrpAssociatedIpAddrTable' defining an associated IP address. notInService(2) should be used to administratively bring the row down. A typical order of operation to add a row is: 1. Create a row in vrrpOperationsTable with createAndWait(5). 2. Create one or more corresponding rows in vrrpAssociatedIpAddrTable. 3. Populate the vrrpOperationsEntry. 4. set vrrpOperationsRowStatus to active(1). A typical order of operation to delete an entry is: 1. Set vrrpOperationsRowStatus to notInService(2). 2. Set the corresponding rows in vrrpAssociatedIpAddrTable to destroy(6) to delete the entry. 3. set vrrpOperationsRowStatus to destroy(6) to delete the entry.")
_C07vrrpAssociatedIpAddrTable_Object = MibTable
c07vrrpAssociatedIpAddrTable = _C07vrrpAssociatedIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 8)
)
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrTable.setDescription("The table of addresses associated with this virtual router.")
_C07vrrpAssociatedIpAddrEntry_Object = MibTableRow
c07vrrpAssociatedIpAddrEntry = _C07vrrpAssociatedIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 8, 1)
)
c07vrrpAssociatedIpAddrEntry.setIndexNames(
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsInetAddrType"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsVrId"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-VRRP-07-MIB", "c07vrrpAssociatedIpAddr"),
)
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrEntry.setDescription("An entry in the table contains an IP address that is associated with a virtual router. The number of rows for a given IP version, VrID and ifIndex will equal the number of IP addresses associated (e.g., backed up) by the virtual router (equivalent to 'vrrpOperationsIpAddrCount'). Rows in the table cannot be modified unless the value of `vrrpOperationsState' has transitioned to `initialize'.")
_C07vrrpAssociatedIpAddr_Type = InetAddress
_C07vrrpAssociatedIpAddr_Object = MibTableColumn
c07vrrpAssociatedIpAddr = _C07vrrpAssociatedIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 8, 1, 1),
    _C07vrrpAssociatedIpAddr_Type()
)
c07vrrpAssociatedIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddr.setReference("RFC 3768 Section 5.3.9")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddr.setDescription("The assigned IP addresses that a virtual router is responsible for backing up.")


class _C07vrrpAssociatedStorageType_Type(StorageType):
    """Custom type c07vrrpAssociatedStorageType based on StorageType"""
    defaultValue = 3


_C07vrrpAssociatedStorageType_Type.__name__ = "StorageType"
_C07vrrpAssociatedStorageType_Object = MibTableColumn
c07vrrpAssociatedStorageType = _C07vrrpAssociatedStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 8, 1, 2),
    _C07vrrpAssociatedStorageType_Type()
)
c07vrrpAssociatedStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpAssociatedStorageType.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpAssociatedStorageType.setReference("RFC4181 section 4.6.4")
if mibBuilder.loadTexts:
    c07vrrpAssociatedStorageType.setDescription("The storage type for this conceptual row. Write access is not required. It is optional to support nonVolatile StorageType enumeration.")
_C07vrrpAssociatedIpAddrRowStatus_Type = RowStatus
_C07vrrpAssociatedIpAddrRowStatus_Object = MibTableColumn
c07vrrpAssociatedIpAddrRowStatus = _C07vrrpAssociatedIpAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 8, 1, 3),
    _C07vrrpAssociatedIpAddrRowStatus_Type()
)
c07vrrpAssociatedIpAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpAssociatedIpAddrRowStatus.setDescription("The row status variable, used according to installation and removal conventions for conceptual rows. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Setting this object to active(1) results in the addition of an associated address for a virtual router. Setting this object to notInService(2) results in administratively bringing down the row. Destroying the entry or setting it to destroy(6) removes the associated address from the virtual router. The use of other values is implementation-dependent. Only vrrpAssociatedStorageType can be modified when the row is in active(1) state for Implementations supporting write access to vrrpAssociatedStorageType Implementations should not allow deletion of the last row corresponding to an active row in vrrpOperationsTable. Refer to description of vrrpOperationsRowStatus for a typical row creation and deletion scenarios.")


class _C07vrrpNewMasterReason_Type(Integer32):
    """Custom type c07vrrpNewMasterReason based on Integer32"""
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
        *(("notmaster", 0),
          ("priority", 1),
          ("preempted", 2),
          ("masterNoResponse", 3))
    )


_C07vrrpNewMasterReason_Type.__name__ = "Integer32"
_C07vrrpNewMasterReason_Object = MibScalar
c07vrrpNewMasterReason = _C07vrrpNewMasterReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 9),
    _C07vrrpNewMasterReason_Type()
)
c07vrrpNewMasterReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    c07vrrpNewMasterReason.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpNewMasterReason.setDescription("This indicates the reason for vrrpNewMaster trap. Used by vrrpTrapNewMaster trap.")


class _C07vrrpTrapProtoErrReason_Type(Integer32):
    """Custom type c07vrrpTrapProtoErrReason based on Integer32"""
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
        *(("ipTtlError", 0),
          ("versionError", 1),
          ("checksumError", 2),
          ("vridError", 3))
    )


_C07vrrpTrapProtoErrReason_Type.__name__ = "Integer32"
_C07vrrpTrapProtoErrReason_Object = MibScalar
c07vrrpTrapProtoErrReason = _C07vrrpTrapProtoErrReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 10),
    _C07vrrpTrapProtoErrReason_Type()
)
c07vrrpTrapProtoErrReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    c07vrrpTrapProtoErrReason.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpTrapProtoErrReason.setDescription("This indicates the reason for protocol error trap. Used by vrrpTrapProtoError trap.")


class _C07vrrpTrapNewMasterCntl_Type(Integer32):
    """Custom type c07vrrpTrapNewMasterCntl based on Integer32"""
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


_C07vrrpTrapNewMasterCntl_Type.__name__ = "Integer32"
_C07vrrpTrapNewMasterCntl_Object = MibScalar
c07vrrpTrapNewMasterCntl = _C07vrrpTrapNewMasterCntl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 11),
    _C07vrrpTrapNewMasterCntl_Type()
)
c07vrrpTrapNewMasterCntl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    c07vrrpTrapNewMasterCntl.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpTrapNewMasterCntl.setDescription("Controls whether the VRRP-enabled router should Generate vrrpTrapNewMaster notification. 'Enabled' results in vrrpTrapNewMaster notifications; 'disabled', results in no vrrpTrapNewMaster notifications.")


class _C07vrrpTrapProtoErrorCntl_Type(Integer32):
    """Custom type c07vrrpTrapProtoErrorCntl based on Integer32"""
    defaultValue = 2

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


_C07vrrpTrapProtoErrorCntl_Type.__name__ = "Integer32"
_C07vrrpTrapProtoErrorCntl_Object = MibScalar
c07vrrpTrapProtoErrorCntl = _C07vrrpTrapProtoErrorCntl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 1, 12),
    _C07vrrpTrapProtoErrorCntl_Type()
)
c07vrrpTrapProtoErrorCntl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    c07vrrpTrapProtoErrorCntl.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpTrapProtoErrorCntl.setDescription("Controls whether the VRRP-enabled router should generate vrrpTrapProtoError notification. 'Enabled' results in vrrpTrapProtoError notifications; 'disabled', results in no vrrpTrapProtoError notifications.")
_C07vrrpStatistics_ObjectIdentity = ObjectIdentity
c07vrrpStatistics = _C07vrrpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2)
)
_C07vrrpRouterChecksumErrors_Type = Counter32
_C07vrrpRouterChecksumErrors_Object = MibScalar
c07vrrpRouterChecksumErrors = _C07vrrpRouterChecksumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 1),
    _C07vrrpRouterChecksumErrors_Type()
)
c07vrrpRouterChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpRouterChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpRouterChecksumErrors.setReference("RFC 3768 Section 5.3.8")
if mibBuilder.loadTexts:
    c07vrrpRouterChecksumErrors.setDescription("The total number of VRRP packets received with an invalid VRRP checksum value.")
_C07vrrpRouterVersionErrors_Type = Counter32
_C07vrrpRouterVersionErrors_Object = MibScalar
c07vrrpRouterVersionErrors = _C07vrrpRouterVersionErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 2),
    _C07vrrpRouterVersionErrors_Type()
)
c07vrrpRouterVersionErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpRouterVersionErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpRouterVersionErrors.setReference("RFC 3768 Section 5.3.1")
if mibBuilder.loadTexts:
    c07vrrpRouterVersionErrors.setDescription("The total number of VRRP packets received with an unknown or unsupported version number.")
_C07vrrpRouterVrIdErrors_Type = Counter32
_C07vrrpRouterVrIdErrors_Object = MibScalar
c07vrrpRouterVrIdErrors = _C07vrrpRouterVrIdErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 3),
    _C07vrrpRouterVrIdErrors_Type()
)
c07vrrpRouterVrIdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpRouterVrIdErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpRouterVrIdErrors.setReference("RFC 3768 Section 5.3.3")
if mibBuilder.loadTexts:
    c07vrrpRouterVrIdErrors.setDescription("The total number of VRRP packets received with an invalid VRID for this virtual router.")
_C07vrrpRouterStatsTable_Object = MibTable
c07vrrpRouterStatsTable = _C07vrrpRouterStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4)
)
if mibBuilder.loadTexts:
    c07vrrpRouterStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpRouterStatsTable.setDescription("Table of virtual router statistics. This object is deprecated in favor of the IP Version Independent object, vrrpRouterStatisticsTable.")
_C07vrrpRouterStatsEntry_Object = MibTableRow
c07vrrpRouterStatsEntry = _C07vrrpRouterStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1)
)
if mibBuilder.loadTexts:
    c07vrrpRouterStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpRouterStatsEntry.setDescription("An entry in the table, containing statistics information about a given virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpRouterStatisticsEntry.")
_C07vrrpStatsBecomeMaster_Type = Counter32
_C07vrrpStatsBecomeMaster_Object = MibTableColumn
c07vrrpStatsBecomeMaster = _C07vrrpStatsBecomeMaster_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 1),
    _C07vrrpStatsBecomeMaster_Type()
)
c07vrrpStatsBecomeMaster.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsBecomeMaster.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsBecomeMaster.setDescription("The total number of times that this virtual router's state has transitioned to MASTER. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsMasterTransitions.")
_C07vrrpStatsAdvertiseRcvd_Type = Counter32
_C07vrrpStatsAdvertiseRcvd_Object = MibTableColumn
c07vrrpStatsAdvertiseRcvd = _C07vrrpStatsAdvertiseRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 2),
    _C07vrrpStatsAdvertiseRcvd_Type()
)
c07vrrpStatsAdvertiseRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsAdvertiseRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsAdvertiseRcvd.setDescription("The total number of VRRP advertisements received by this virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsRcvdAdvertisements.")
_C07vrrpStatsAdvertiseIntervalErrors_Type = Counter32
_C07vrrpStatsAdvertiseIntervalErrors_Object = MibTableColumn
c07vrrpStatsAdvertiseIntervalErrors = _C07vrrpStatsAdvertiseIntervalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 3),
    _C07vrrpStatsAdvertiseIntervalErrors_Type()
)
c07vrrpStatsAdvertiseIntervalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsAdvertiseIntervalErrors.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsAdvertiseIntervalErrors.setDescription("The total number of VRRP advertisement packets received for which the advertisement interval is different than the one configured for the local virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsAdvIntervalErrors.")
_C07vrrpStatsAuthFailures_Type = Counter32
_C07vrrpStatsAuthFailures_Object = MibTableColumn
c07vrrpStatsAuthFailures = _C07vrrpStatsAuthFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 4),
    _C07vrrpStatsAuthFailures_Type()
)
c07vrrpStatsAuthFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsAuthFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsAuthFailures.setDescription("The total number of VRRP packets received that do not pass the authentication check. This object is deprecated in the IP Version MIB.")
_C07vrrpStatsIpTtlErrors_Type = Counter32
_C07vrrpStatsIpTtlErrors_Object = MibTableColumn
c07vrrpStatsIpTtlErrors = _C07vrrpStatsIpTtlErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 5),
    _C07vrrpStatsIpTtlErrors_Type()
)
c07vrrpStatsIpTtlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsIpTtlErrors.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsIpTtlErrors.setDescription("The total number of VRRP packets received by the virtual router with IP TTL (Time-To-Live) not equal to 255. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsIpTtlErrors.")
_C07vrrpStatsPriorityZeroPktsRcvd_Type = Counter32
_C07vrrpStatsPriorityZeroPktsRcvd_Object = MibTableColumn
c07vrrpStatsPriorityZeroPktsRcvd = _C07vrrpStatsPriorityZeroPktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 6),
    _C07vrrpStatsPriorityZeroPktsRcvd_Type()
)
c07vrrpStatsPriorityZeroPktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsPriorityZeroPktsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsPriorityZeroPktsRcvd.setDescription("The total number of VRRP packets received by the virtual router with a priority of '0'. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsRcvdPriZeroPackets.")
_C07vrrpStatsPriorityZeroPktsSent_Type = Counter32
_C07vrrpStatsPriorityZeroPktsSent_Object = MibTableColumn
c07vrrpStatsPriorityZeroPktsSent = _C07vrrpStatsPriorityZeroPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 7),
    _C07vrrpStatsPriorityZeroPktsSent_Type()
)
c07vrrpStatsPriorityZeroPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsPriorityZeroPktsSent.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsPriorityZeroPktsSent.setDescription("The total number of VRRP packets sent by the virtual router with a priority of '0'. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsSentPriZeroPackets.")
_C07vrrpStatsInvalidTypePktsRcvd_Type = Counter32
_C07vrrpStatsInvalidTypePktsRcvd_Object = MibTableColumn
c07vrrpStatsInvalidTypePktsRcvd = _C07vrrpStatsInvalidTypePktsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 8),
    _C07vrrpStatsInvalidTypePktsRcvd_Type()
)
c07vrrpStatsInvalidTypePktsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsInvalidTypePktsRcvd.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsInvalidTypePktsRcvd.setDescription("The number of VRRP packets received by the virtual router with an invalid value in the 'type' field. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsRcvdInvalidTypePkts.")
_C07vrrpStatsAddressListErrors_Type = Counter32
_C07vrrpStatsAddressListErrors_Object = MibTableColumn
c07vrrpStatsAddressListErrors = _C07vrrpStatsAddressListErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 9),
    _C07vrrpStatsAddressListErrors_Type()
)
c07vrrpStatsAddressListErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsAddressListErrors.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsAddressListErrors.setDescription("The total number of packets received for which the address list does not match the locally configured list for the virtual router. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsAddressListErrors.")
_C07vrrpStatsInvalidAuthType_Type = Counter32
_C07vrrpStatsInvalidAuthType_Object = MibTableColumn
c07vrrpStatsInvalidAuthType = _C07vrrpStatsInvalidAuthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 10),
    _C07vrrpStatsInvalidAuthType_Type()
)
c07vrrpStatsInvalidAuthType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsInvalidAuthType.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsInvalidAuthType.setDescription("The total number of packets received with an unknown authentication type. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsPacketLengthErrors.")
_C07vrrpStatsAuthTypeMismatch_Type = Counter32
_C07vrrpStatsAuthTypeMismatch_Object = MibTableColumn
c07vrrpStatsAuthTypeMismatch = _C07vrrpStatsAuthTypeMismatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 11),
    _C07vrrpStatsAuthTypeMismatch_Type()
)
c07vrrpStatsAuthTypeMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsAuthTypeMismatch.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsAuthTypeMismatch.setDescription("The total number of packets received with 'Auth Type' not equal to the locally configured authentication method (`vrrpOperAuthType'). This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsRcvdInvalidAuthentications.")
_C07vrrpStatsPacketLengthErrors_Type = Counter32
_C07vrrpStatsPacketLengthErrors_Object = MibTableColumn
c07vrrpStatsPacketLengthErrors = _C07vrrpStatsPacketLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 4, 1, 12),
    _C07vrrpStatsPacketLengthErrors_Type()
)
c07vrrpStatsPacketLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatsPacketLengthErrors.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsPacketLengthErrors.setDescription("The total number of packets received with a packet length less than the length of the VRRP header. This object is deprecated in favor of the IP Version Independent object, vrrpStatisticsPacketLengthErrors.")
_C07vrrpRouterStatisticsTable_Object = MibTable
c07vrrpRouterStatisticsTable = _C07vrrpRouterStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5)
)
if mibBuilder.loadTexts:
    c07vrrpRouterStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpRouterStatisticsTable.setDescription("Table of virtual router statistics.")
_C07vrrpRouterStatisticsEntry_Object = MibTableRow
c07vrrpRouterStatisticsEntry = _C07vrrpRouterStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1)
)
if mibBuilder.loadTexts:
    c07vrrpRouterStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpRouterStatisticsEntry.setDescription("An entry in the table, containing statistics information about a given virtual router.")
_C07vrrpStatisticsMasterTransitions_Type = Counter32
_C07vrrpStatisticsMasterTransitions_Object = MibTableColumn
c07vrrpStatisticsMasterTransitions = _C07vrrpStatisticsMasterTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 1),
    _C07vrrpStatisticsMasterTransitions_Type()
)
c07vrrpStatisticsMasterTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsMasterTransitions.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsMasterTransitions.setDescription("The total number of times that this virtual router's state has transitioned to MASTER. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsRcvdAdvertisements_Type = Counter32
_C07vrrpStatisticsRcvdAdvertisements_Object = MibTableColumn
c07vrrpStatisticsRcvdAdvertisements = _C07vrrpStatisticsRcvdAdvertisements_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 2),
    _C07vrrpStatisticsRcvdAdvertisements_Type()
)
c07vrrpStatisticsRcvdAdvertisements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdAdvertisements.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdAdvertisements.setDescription("The total number of VRRP advertisements received by this virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsAdvIntervalErrors_Type = Counter32
_C07vrrpStatisticsAdvIntervalErrors_Object = MibTableColumn
c07vrrpStatisticsAdvIntervalErrors = _C07vrrpStatisticsAdvIntervalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 3),
    _C07vrrpStatisticsAdvIntervalErrors_Type()
)
c07vrrpStatisticsAdvIntervalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsAdvIntervalErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsAdvIntervalErrors.setDescription("The total number of VRRP advertisement packets received for which the advertisement interval is different than the one configured for the local virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsIpTtlErrors_Type = Counter32
_C07vrrpStatisticsIpTtlErrors_Object = MibTableColumn
c07vrrpStatisticsIpTtlErrors = _C07vrrpStatisticsIpTtlErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 4),
    _C07vrrpStatisticsIpTtlErrors_Type()
)
c07vrrpStatisticsIpTtlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsIpTtlErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsIpTtlErrors.setReference("RFC3768 Section 5.2.3")
if mibBuilder.loadTexts:
    c07vrrpStatisticsIpTtlErrors.setDescription("The total number of VRRP packets received by the Virtual router with IPv4 TTL (for VRRP over IPv4) or IPv6 Hop Limit (for VRRP over IPv6) not equal to 255. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsRcvdPriZeroPackets_Type = Counter32
_C07vrrpStatisticsRcvdPriZeroPackets_Object = MibTableColumn
c07vrrpStatisticsRcvdPriZeroPackets = _C07vrrpStatisticsRcvdPriZeroPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 5),
    _C07vrrpStatisticsRcvdPriZeroPackets_Type()
)
c07vrrpStatisticsRcvdPriZeroPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdPriZeroPackets.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdPriZeroPackets.setReference("RFC3768 Section 5.3.4")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdPriZeroPackets.setDescription("The total number of VRRP packets received by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsSentPriZeroPackets_Type = Counter32
_C07vrrpStatisticsSentPriZeroPackets_Object = MibTableColumn
c07vrrpStatisticsSentPriZeroPackets = _C07vrrpStatisticsSentPriZeroPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 6),
    _C07vrrpStatisticsSentPriZeroPackets_Type()
)
c07vrrpStatisticsSentPriZeroPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsSentPriZeroPackets.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsSentPriZeroPackets.setReference("RFC3768 Section 5.3.4")
if mibBuilder.loadTexts:
    c07vrrpStatisticsSentPriZeroPackets.setDescription("The total number of VRRP packets sent by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsRcvdInvalidTypePkts_Type = Counter32
_C07vrrpStatisticsRcvdInvalidTypePkts_Object = MibTableColumn
c07vrrpStatisticsRcvdInvalidTypePkts = _C07vrrpStatisticsRcvdInvalidTypePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 7),
    _C07vrrpStatisticsRcvdInvalidTypePkts_Type()
)
c07vrrpStatisticsRcvdInvalidTypePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdInvalidTypePkts.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdInvalidTypePkts.setDescription("The number of VRRP packets received by the virtual router with an invalid value in the 'type' field. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsAddressListErrors_Type = Counter32
_C07vrrpStatisticsAddressListErrors_Object = MibTableColumn
c07vrrpStatisticsAddressListErrors = _C07vrrpStatisticsAddressListErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 8),
    _C07vrrpStatisticsAddressListErrors_Type()
)
c07vrrpStatisticsAddressListErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsAddressListErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsAddressListErrors.setDescription("The total number of packets received for which the address list does not match the locally configured list for the virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsPacketLengthErrors_Type = Counter32
_C07vrrpStatisticsPacketLengthErrors_Object = MibTableColumn
c07vrrpStatisticsPacketLengthErrors = _C07vrrpStatisticsPacketLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 9),
    _C07vrrpStatisticsPacketLengthErrors_Type()
)
c07vrrpStatisticsPacketLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsPacketLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsPacketLengthErrors.setDescription("The total number of packets received with a packet length less than the length of the VRRP header. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpStatisticsDiscontinuityTime.")
_C07vrrpStatisticsRcvdInvalidAuthentications_Type = Counter32
_C07vrrpStatisticsRcvdInvalidAuthentications_Object = MibTableColumn
c07vrrpStatisticsRcvdInvalidAuthentications = _C07vrrpStatisticsRcvdInvalidAuthentications_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 10),
    _C07vrrpStatisticsRcvdInvalidAuthentications_Type()
)
c07vrrpStatisticsRcvdInvalidAuthentications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdInvalidAuthentications.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdInvalidAuthentications.setReference("RFC3768 Section 5.3.6")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRcvdInvalidAuthentications.setDescription("The total number of packets received with an unknown authentication type.")
_C07vrrpStatisticsDiscontinuityTime_Type = TimeStamp
_C07vrrpStatisticsDiscontinuityTime_Object = MibTableColumn
c07vrrpStatisticsDiscontinuityTime = _C07vrrpStatisticsDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 11),
    _C07vrrpStatisticsDiscontinuityTime_Type()
)
c07vrrpStatisticsDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this entry's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_C07vrrpStatisticsRefreshRate_Type = Unsigned32
_C07vrrpStatisticsRefreshRate_Object = MibTableColumn
c07vrrpStatisticsRefreshRate = _C07vrrpStatisticsRefreshRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 2, 5, 1, 12),
    _C07vrrpStatisticsRefreshRate_Type()
)
c07vrrpStatisticsRefreshRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRefreshRate.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRefreshRate.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    c07vrrpStatisticsRefreshRate.setDescription("The minimum reasonable polling interval for this entry. This object provides an indication of the minimum Amount of time required to update the counters in this entry.")
_C07vrrpConformance_ObjectIdentity = ObjectIdentity
c07vrrpConformance = _C07vrrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3)
)
_C07vrrpMIBCompliances_ObjectIdentity = ObjectIdentity
c07vrrpMIBCompliances = _C07vrrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 1)
)
_C07vrrpMIBGroups_ObjectIdentity = ObjectIdentity
c07vrrpMIBGroups = _C07vrrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2)
)
c07vrrpOperEntry.registerAugmentions(
    ("CISCO-IETF-VRRP-07-MIB",
     "c07vrrpRouterStatsEntry")
)
c07vrrpRouterStatsEntry.setIndexNames(*c07vrrpOperEntry.getIndexNames())
c07vrrpOperationsEntry.registerAugmentions(
    ("CISCO-IETF-VRRP-07-MIB",
     "c07vrrpRouterStatisticsEntry")
)
c07vrrpRouterStatisticsEntry.setIndexNames(*c07vrrpOperationsEntry.getIndexNames())

# Managed Objects groups

c07vrrpOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 1)
)
c07vrrpOperGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpNodeVersion"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNotificationCntl"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperVirtualMacAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperState"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperAdminState"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperPriority"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperIpAddrCount"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperMasterIpAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperPrimaryIpAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperAuthType"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperAuthKey"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperAdvertisementInterval"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperPreemptMode"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperVirtualRouterUpTime"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperProtocol"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperRowStatus"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpAssoIpAddrRowStatus"))
)
if mibBuilder.loadTexts:
    c07vrrpOperGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpOperGroup.setDescription("Conformance group for VRRP operations.")

c07vrrpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 2)
)
c07vrrpStatsGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterChecksumErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterVersionErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterVrIdErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsBecomeMaster"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsAdvertiseRcvd"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsAdvertiseIntervalErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsAuthFailures"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsIpTtlErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsPriorityZeroPktsRcvd"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsPriorityZeroPktsSent"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsInvalidTypePktsRcvd"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsAddressListErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsInvalidAuthType"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsAuthTypeMismatch"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsPacketLengthErrors"))
)
if mibBuilder.loadTexts:
    c07vrrpStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpStatsGroup.setDescription("Conformance group for VRRP statistics.")

c07vrrpTrapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 3)
)
c07vrrpTrapGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapPacketSrc"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapAuthErrorType"))
)
if mibBuilder.loadTexts:
    c07vrrpTrapGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    c07vrrpTrapGroup.setDescription("Conformance group for objects contained in VRRP notifications.")

c07vrrpOperationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 5)
)
c07vrrpOperationsGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapNewMasterCntl"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapProtoErrorCntl"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsVirtualMacAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsState"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsPriority"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsMasterIpAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsAdvInterval"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsPreemptMode"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsAcceptMode"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsUpTime"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsStorageType"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsRowStatus"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsAddrCount"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsPrimaryIpAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpAssociatedStorageType"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpAssociatedIpAddrRowStatus"))
)
if mibBuilder.loadTexts:
    c07vrrpOperationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpOperationsGroup.setDescription("Conformance group for VRRP over IPv4 and IPv6 operations.")

c07vrrpStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 6)
)
c07vrrpStatisticsGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterChecksumErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterVersionErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpRouterVrIdErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsMasterTransitions"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsRcvdAdvertisements"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsAdvIntervalErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsRcvdPriZeroPackets"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsSentPriZeroPackets"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsRcvdInvalidTypePkts"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsIpTtlErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsAddressListErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsPacketLengthErrors"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsRcvdInvalidAuthentications"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsDiscontinuityTime"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsRefreshRate"))
)
if mibBuilder.loadTexts:
    c07vrrpStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpStatisticsGroup.setDescription("Conformance group for VRRP over IPv4 and IPv6 statistics.")

c07vrrpTrapInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 8)
)
c07vrrpTrapInfoGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapProtoErrReason"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNewMasterReason"))
)
if mibBuilder.loadTexts:
    c07vrrpTrapInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    c07vrrpTrapInfoGroup.setDescription("Conformance group for objects contained in VRRP notifications.")


# Notification objects

c07vrrpTrapNewMaster = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 0, 1)
)
c07vrrpTrapNewMaster.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsMasterIpAddr"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNewMasterReason"))
)
if mibBuilder.loadTexts:
    c07vrrpTrapNewMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    c07vrrpTrapNewMaster.setDescription("The newMaster trap indicates that the sending agent has transitioned to 'Master' state.")

c07vrrpTrapAuthFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 0, 2)
)
c07vrrpTrapAuthFailure.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapPacketSrc"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapAuthErrorType"))
)
if mibBuilder.loadTexts:
    c07vrrpTrapAuthFailure.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    c07vrrpTrapAuthFailure.setDescription("A vrrpAuthFailure trap signifies that a packet has been received from a router whose authentication key or authentication type conflicts with this router's authentication key or authentication type. Implementation of this trap is optional. This object is has been deprecated.")

c07vrrpTrapProtoError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 0, 3)
)
c07vrrpTrapProtoError.setObjects(
    ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapProtoErrReason")
)
if mibBuilder.loadTexts:
    c07vrrpTrapProtoError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    c07vrrpTrapProtoError.setDescription("The error trap indicates that the sending agent has encountered the protocol error indicated by vrrpTrapProtoErrorReason.")


# Notifications groups

c07vrrpNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 4)
)
c07vrrpNotificationGroup.setObjects(
    ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapAuthFailure")
)
if mibBuilder.loadTexts:
    c07vrrpNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    c07vrrpNotificationGroup.setDescription("The VRRP MIB Notification Group.")

c07vrrpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 2, 9)
)
c07vrrpNotificationsGroup.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapNewMaster"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapProtoError"))
)
if mibBuilder.loadTexts:
    c07vrrpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    c07vrrpNotificationsGroup.setDescription("The VRRP MIB Notification Group.")


# Agent capabilities


# Module compliance

c07vrrpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 1, 1)
)
c07vrrpMIBCompliance.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatsGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNotificationGroup"))
)
if mibBuilder.loadTexts:
    c07vrrpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    c07vrrpMIBCompliance.setDescription("This compliance is deprecated in favour of vrrpModuleFullCompliance.")

c07vrrpModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 1, 2)
)
c07vrrpModuleFullCompliance.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapInfoGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    c07vrrpModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    c07vrrpModuleFullCompliance.setDescription("The compliance statement for both VRRP for IPv4 and VRRP for IPv6 implementations.")

c07vrrpModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 143, 3, 1, 3)
)
c07vrrpModuleReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-VRRP-07-MIB", "c07vrrpOperationsGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpStatisticsGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpTrapInfoGroup"),
        ("CISCO-IETF-VRRP-07-MIB", "c07vrrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    c07vrrpModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    c07vrrpModuleReadOnlyCompliance.setDescription("When this MIB is implemented without support for read- create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VRRP-07-MIB",
    **{"C07VrId": C07VrId,
       "ciscoVrrp07MIB": ciscoVrrp07MIB,
       "c07vrrpNotifications": c07vrrpNotifications,
       "c07vrrpTrapNewMaster": c07vrrpTrapNewMaster,
       "c07vrrpTrapAuthFailure": c07vrrpTrapAuthFailure,
       "c07vrrpTrapProtoError": c07vrrpTrapProtoError,
       "c07vrrpOperations": c07vrrpOperations,
       "c07vrrpNodeVersion": c07vrrpNodeVersion,
       "c07vrrpNotificationCntl": c07vrrpNotificationCntl,
       "c07vrrpOperTable": c07vrrpOperTable,
       "c07vrrpOperEntry": c07vrrpOperEntry,
       "c07vrrpOperVrId": c07vrrpOperVrId,
       "c07vrrpOperVirtualMacAddr": c07vrrpOperVirtualMacAddr,
       "c07vrrpOperState": c07vrrpOperState,
       "c07vrrpOperAdminState": c07vrrpOperAdminState,
       "c07vrrpOperPriority": c07vrrpOperPriority,
       "c07vrrpOperIpAddrCount": c07vrrpOperIpAddrCount,
       "c07vrrpOperMasterIpAddr": c07vrrpOperMasterIpAddr,
       "c07vrrpOperPrimaryIpAddr": c07vrrpOperPrimaryIpAddr,
       "c07vrrpOperAuthType": c07vrrpOperAuthType,
       "c07vrrpOperAuthKey": c07vrrpOperAuthKey,
       "c07vrrpOperAdvertisementInterval": c07vrrpOperAdvertisementInterval,
       "c07vrrpOperPreemptMode": c07vrrpOperPreemptMode,
       "c07vrrpOperVirtualRouterUpTime": c07vrrpOperVirtualRouterUpTime,
       "c07vrrpOperProtocol": c07vrrpOperProtocol,
       "c07vrrpOperRowStatus": c07vrrpOperRowStatus,
       "c07vrrpAssoIpAddrTable": c07vrrpAssoIpAddrTable,
       "c07vrrpAssoIpAddrEntry": c07vrrpAssoIpAddrEntry,
       "c07vrrpAssoIpAddr": c07vrrpAssoIpAddr,
       "c07vrrpAssoIpAddrRowStatus": c07vrrpAssoIpAddrRowStatus,
       "c07vrrpTrapPacketSrc": c07vrrpTrapPacketSrc,
       "c07vrrpTrapAuthErrorType": c07vrrpTrapAuthErrorType,
       "c07vrrpOperationsTable": c07vrrpOperationsTable,
       "c07vrrpOperationsEntry": c07vrrpOperationsEntry,
       "c07vrrpOperationsInetAddrType": c07vrrpOperationsInetAddrType,
       "c07vrrpOperationsVrId": c07vrrpOperationsVrId,
       "c07vrrpOperationsVirtualMacAddr": c07vrrpOperationsVirtualMacAddr,
       "c07vrrpOperationsState": c07vrrpOperationsState,
       "c07vrrpOperationsPriority": c07vrrpOperationsPriority,
       "c07vrrpOperationsAddrCount": c07vrrpOperationsAddrCount,
       "c07vrrpOperationsMasterIpAddr": c07vrrpOperationsMasterIpAddr,
       "c07vrrpOperationsPrimaryIpAddr": c07vrrpOperationsPrimaryIpAddr,
       "c07vrrpOperationsAdvInterval": c07vrrpOperationsAdvInterval,
       "c07vrrpOperationsPreemptMode": c07vrrpOperationsPreemptMode,
       "c07vrrpOperationsAcceptMode": c07vrrpOperationsAcceptMode,
       "c07vrrpOperationsUpTime": c07vrrpOperationsUpTime,
       "c07vrrpOperationsStorageType": c07vrrpOperationsStorageType,
       "c07vrrpOperationsRowStatus": c07vrrpOperationsRowStatus,
       "c07vrrpAssociatedIpAddrTable": c07vrrpAssociatedIpAddrTable,
       "c07vrrpAssociatedIpAddrEntry": c07vrrpAssociatedIpAddrEntry,
       "c07vrrpAssociatedIpAddr": c07vrrpAssociatedIpAddr,
       "c07vrrpAssociatedStorageType": c07vrrpAssociatedStorageType,
       "c07vrrpAssociatedIpAddrRowStatus": c07vrrpAssociatedIpAddrRowStatus,
       "c07vrrpNewMasterReason": c07vrrpNewMasterReason,
       "c07vrrpTrapProtoErrReason": c07vrrpTrapProtoErrReason,
       "c07vrrpTrapNewMasterCntl": c07vrrpTrapNewMasterCntl,
       "c07vrrpTrapProtoErrorCntl": c07vrrpTrapProtoErrorCntl,
       "c07vrrpStatistics": c07vrrpStatistics,
       "c07vrrpRouterChecksumErrors": c07vrrpRouterChecksumErrors,
       "c07vrrpRouterVersionErrors": c07vrrpRouterVersionErrors,
       "c07vrrpRouterVrIdErrors": c07vrrpRouterVrIdErrors,
       "c07vrrpRouterStatsTable": c07vrrpRouterStatsTable,
       "c07vrrpRouterStatsEntry": c07vrrpRouterStatsEntry,
       "c07vrrpStatsBecomeMaster": c07vrrpStatsBecomeMaster,
       "c07vrrpStatsAdvertiseRcvd": c07vrrpStatsAdvertiseRcvd,
       "c07vrrpStatsAdvertiseIntervalErrors": c07vrrpStatsAdvertiseIntervalErrors,
       "c07vrrpStatsAuthFailures": c07vrrpStatsAuthFailures,
       "c07vrrpStatsIpTtlErrors": c07vrrpStatsIpTtlErrors,
       "c07vrrpStatsPriorityZeroPktsRcvd": c07vrrpStatsPriorityZeroPktsRcvd,
       "c07vrrpStatsPriorityZeroPktsSent": c07vrrpStatsPriorityZeroPktsSent,
       "c07vrrpStatsInvalidTypePktsRcvd": c07vrrpStatsInvalidTypePktsRcvd,
       "c07vrrpStatsAddressListErrors": c07vrrpStatsAddressListErrors,
       "c07vrrpStatsInvalidAuthType": c07vrrpStatsInvalidAuthType,
       "c07vrrpStatsAuthTypeMismatch": c07vrrpStatsAuthTypeMismatch,
       "c07vrrpStatsPacketLengthErrors": c07vrrpStatsPacketLengthErrors,
       "c07vrrpRouterStatisticsTable": c07vrrpRouterStatisticsTable,
       "c07vrrpRouterStatisticsEntry": c07vrrpRouterStatisticsEntry,
       "c07vrrpStatisticsMasterTransitions": c07vrrpStatisticsMasterTransitions,
       "c07vrrpStatisticsRcvdAdvertisements": c07vrrpStatisticsRcvdAdvertisements,
       "c07vrrpStatisticsAdvIntervalErrors": c07vrrpStatisticsAdvIntervalErrors,
       "c07vrrpStatisticsIpTtlErrors": c07vrrpStatisticsIpTtlErrors,
       "c07vrrpStatisticsRcvdPriZeroPackets": c07vrrpStatisticsRcvdPriZeroPackets,
       "c07vrrpStatisticsSentPriZeroPackets": c07vrrpStatisticsSentPriZeroPackets,
       "c07vrrpStatisticsRcvdInvalidTypePkts": c07vrrpStatisticsRcvdInvalidTypePkts,
       "c07vrrpStatisticsAddressListErrors": c07vrrpStatisticsAddressListErrors,
       "c07vrrpStatisticsPacketLengthErrors": c07vrrpStatisticsPacketLengthErrors,
       "c07vrrpStatisticsRcvdInvalidAuthentications": c07vrrpStatisticsRcvdInvalidAuthentications,
       "c07vrrpStatisticsDiscontinuityTime": c07vrrpStatisticsDiscontinuityTime,
       "c07vrrpStatisticsRefreshRate": c07vrrpStatisticsRefreshRate,
       "c07vrrpConformance": c07vrrpConformance,
       "c07vrrpMIBCompliances": c07vrrpMIBCompliances,
       "c07vrrpMIBCompliance": c07vrrpMIBCompliance,
       "c07vrrpModuleFullCompliance": c07vrrpModuleFullCompliance,
       "c07vrrpModuleReadOnlyCompliance": c07vrrpModuleReadOnlyCompliance,
       "c07vrrpMIBGroups": c07vrrpMIBGroups,
       "c07vrrpOperGroup": c07vrrpOperGroup,
       "c07vrrpStatsGroup": c07vrrpStatsGroup,
       "c07vrrpTrapGroup": c07vrrpTrapGroup,
       "c07vrrpNotificationGroup": c07vrrpNotificationGroup,
       "c07vrrpOperationsGroup": c07vrrpOperationsGroup,
       "c07vrrpStatisticsGroup": c07vrrpStatisticsGroup,
       "c07vrrpTrapInfoGroup": c07vrrpTrapInfoGroup,
       "c07vrrpNotificationsGroup": c07vrrpNotificationsGroup}
)
