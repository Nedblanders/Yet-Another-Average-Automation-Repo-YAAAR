# SNMP MIB module (CISCO-VTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:54 2026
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

(Cisco2KVlanList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Cisco2KVlanList")

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVtpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46)
)
if mibBuilder.loadTexts:
    ciscoVtpMIB.setRevisions(
        ("2013-10-14 00:00",
         "2010-05-12 00:00",
         "2009-12-03 00:00",
         "2008-03-07 00:00",
         "2007-10-04 00:00",
         "2006-02-17 00:00",
         "2004-02-11 00:00",
         "2003-11-21 00:00",
         "2003-08-08 00:00",
         "2003-07-11 00:00",
         "2003-04-16 00:00",
         "2002-04-10 00:00",
         "2002-02-28 00:00",
         "2001-08-03 00:00",
         "2001-02-26 00:00",
         "2001-02-12 00:00",
         "2000-09-19 00:00",
         "2000-04-10 00:00",
         "2000-01-06 00:00",
         "1999-02-25 11:30",
         "1999-01-05 11:30",
         "1998-05-19 11:30",
         "1997-08-08 11:38",
         "1997-05-09 11:30",
         "1997-02-24 11:15",
         "1997-01-27 17:30",
         "1996-09-16 12:30",
         "1996-07-17 12:30",
         "1996-01-18 18:20")
    )
if mibBuilder.loadTexts:
    ciscoVtpMIB.setLastUpdated("201310140000Z")
if mibBuilder.loadTexts:
    ciscoVtpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVtpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVtpMIB.setDescription("The MIB module for entities implementing the VTP protocol and Vlan management.")


# Types definitions


# TEXTUAL-CONVENTIONS



class VlanIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )

    if mibBuilder.loadTexts:
        description = "The VLAN-id of a VLAN on ISL or 802.1q trunks. Modification of default parameters is allowed. Implementations are allowed to restrict the range of VLANs. For entities support up to 1024 VLANS. VLANs above 1000 are reserved for default VLANs and future use. Modification of default parameters is allowed. Creation or deletion of VLANs above 1000 is not allowed. For a new object which needs the vlan-id of a VLAN as its SYNTAX, it is suggested to import VlanIndex from Q-BRIDGE-MIB instead of importing this TC here in CISCO-VTP-MIB."


class ManagementDomainIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary integer-value to uniquely identify a management domain on the local system."


class VlanType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("ethernet", 1),
          ("fddi", 2),
          ("tokenRing", 3),
          ("fddiNet", 4),
          ("trNet", 5),
          ("deprecated", 6))
    )

    if mibBuilder.loadTexts:
        description = "The type of a VLAN. Note that the 'ethernet' type, is used for any ethernet or 802.3 VLAN, including an ATM Ethernet ELAN; and the 'tokenRing' ('trCrf') type is used for each VLAN representing a single logical 802.5 ring including an ATM Token-Ring ELAN. The 'trCrf' type is used for token ring VLANs made up of (at most) one transparently bridged LAN segment. The 'trBrf' type is used for VLANs which represent the scope of many 'trCrf' VLANs all connected together via source route bridging. The token ring 'trBrf' can be said to represent the bridged broadcast domain."


class VlanTypeExt(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("vtpmanageable", 0),
          ("internal", 1),
          ("reserved", 2),
          ("rspan", 3),
          ("dynamicGvrp", 4))
    )
    if mibBuilder.loadTexts:
        description = "The additional type information of VLAN. vtpmanageable(0) An user defined VLAN which is manageable through VTP protocol. The value of this bit cannot be changed. internal(1) An internal VLAN created by the device. Internal VLANs cannot be created or deleted. The value of this bit cannot be changed. reserved(2) A VLAN reserved by the device. Reserved VLANs cannot be created or deleted. The value of this bit cannot be changed. rspan(3) A VLAN created to exclusively carry the traffic for a Remote Switched Port Analyzer (RSPAN). This bit can only be set or cleared during the VLAN creation. Once the VLAN is created, the value of this bit cannot be modified. dynamicGvrp(4) A VLAN dynamically created by GVRP (GARP VLAN Registration Protocol) propagation. The value of this bit cannot be changed."
    if mibBuilder.loadTexts:
        reference = "RFC2674."


# MIB Managed Objects in the order of their OIDs

_VtpMIBObjects_ObjectIdentity = ObjectIdentity
vtpMIBObjects = _VtpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1)
)
_VtpStatus_ObjectIdentity = ObjectIdentity
vtpStatus = _VtpStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1)
)


class _VtpVersion_Type(Integer32):
    """Custom type vtpVersion based on Integer32"""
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
        *(("one", 1),
          ("two", 2),
          ("none", 3),
          ("three", 4))
    )


_VtpVersion_Type.__name__ = "Integer32"
_VtpVersion_Object = MibScalar
vtpVersion = _VtpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1, 1),
    _VtpVersion_Type()
)
vtpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVersion.setStatus("current")
if mibBuilder.loadTexts:
    vtpVersion.setDescription("The version of VTP in use on the local system. A device will report its version capability and not any particular version in use on the device. If the device does not support vtp, the version is none(3).")


class _VtpMaxVlanStorage_Type(Integer32):
    """Custom type vtpMaxVlanStorage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1023),
    )


_VtpMaxVlanStorage_Type.__name__ = "Integer32"
_VtpMaxVlanStorage_Object = MibScalar
vtpMaxVlanStorage = _VtpMaxVlanStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1, 2),
    _VtpMaxVlanStorage_Type()
)
vtpMaxVlanStorage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpMaxVlanStorage.setStatus("current")
if mibBuilder.loadTexts:
    vtpMaxVlanStorage.setDescription("An estimate of the maximum number of VLANs about which the local system can recover complete VTP information after a reboot. If the number of defined VLANs is greater than this value, then the system can not act as a VTP Server. For a device which has no means to calculate the estimated number, this value is -1.")
_VtpNotificationsEnabled_Type = TruthValue
_VtpNotificationsEnabled_Object = MibScalar
vtpNotificationsEnabled = _VtpNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1, 3),
    _VtpNotificationsEnabled_Type()
)
vtpNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vtpNotificationsEnabled.setDescription("An indication of whether the notifications/traps defined by the vtpConfigNotificationsGroup, vtpConfigNotificationsGroup2, and vtpConfigNotificationsGroup8 are enabled.")
_VtpVlanCreatedNotifEnabled_Type = TruthValue
_VtpVlanCreatedNotifEnabled_Object = MibScalar
vtpVlanCreatedNotifEnabled = _VtpVlanCreatedNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1, 4),
    _VtpVlanCreatedNotifEnabled_Type()
)
vtpVlanCreatedNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpVlanCreatedNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanCreatedNotifEnabled.setDescription("An indication of whether the notification should be generated when a VLAN is created. If the value of this object is 'true' then the vtpVlanCreated notification will be generated. If the value of this object is 'false' then the vtpVlanCreated notification will not be generated.")
_VtpVlanDeletedNotifEnabled_Type = TruthValue
_VtpVlanDeletedNotifEnabled_Object = MibScalar
vtpVlanDeletedNotifEnabled = _VtpVlanDeletedNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 1, 5),
    _VtpVlanDeletedNotifEnabled_Type()
)
vtpVlanDeletedNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpVlanDeletedNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanDeletedNotifEnabled.setDescription("An indication of whether the notification should be generated when a VLAN is deleted. If the value of this object is 'true' then the vtpVlanDeleted notification will be generated. If the value of this object is 'false' then the vtpVlanDeleted notification will not be generated.")
_VlanManagementDomains_ObjectIdentity = ObjectIdentity
vlanManagementDomains = _VlanManagementDomains_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2)
)
_ManagementDomainTable_Object = MibTable
managementDomainTable = _ManagementDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1)
)
if mibBuilder.loadTexts:
    managementDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainTable.setDescription("The table containing information on the management domains in which the local system is participating. Devices which support only one management domain will support just one row in this table, and will not let it be deleted nor let other rows be created. Devices which support multiple management domains will allow rows to be created and deleted, but will not allow the last row to be deleted. If the device does not support VTP, the table is read-only.")
_ManagementDomainEntry_Object = MibTableRow
managementDomainEntry = _ManagementDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1)
)
managementDomainEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
)
if mibBuilder.loadTexts:
    managementDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainEntry.setDescription("Information about the status of one management domain.")
_ManagementDomainIndex_Type = ManagementDomainIndex
_ManagementDomainIndex_Object = MibTableColumn
managementDomainIndex = _ManagementDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 1),
    _ManagementDomainIndex_Type()
)
managementDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    managementDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainIndex.setDescription("An arbitrary value to uniquely identify the management domain on the local system.")


class _ManagementDomainName_Type(DisplayString):
    """Custom type managementDomainName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_ManagementDomainName_Type.__name__ = "DisplayString"
_ManagementDomainName_Object = MibTableColumn
managementDomainName = _ManagementDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 2),
    _ManagementDomainName_Type()
)
managementDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainName.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainName.setDescription("The management name of a domain in which the local system is participating. The zero-length name corresponds to the 'no management-domain' state which is the initial value at installation-time if not configured otherwise. Note that the zero-length name does not correspond to an operational management domain, and a device does not send VTP advertisements while in the 'no management-domain' state. A device leaves the 'no management-domain' state when it obtains a management-domain name, either through configuration or through inheriting the management-domain name from a received VTP advertisement. When the value of an existing instance of this object is modified by network management, the local system should re- initialize its VLAN information (for the given management domain) as if it had just been configured with a management domain name at installation time.")


class _ManagementDomainLocalMode_Type(Integer32):
    """Custom type managementDomainLocalMode based on Integer32"""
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
        *(("client", 1),
          ("server", 2),
          ("transparent", 3),
          ("off", 4))
    )


_ManagementDomainLocalMode_Type.__name__ = "Integer32"
_ManagementDomainLocalMode_Object = MibTableColumn
managementDomainLocalMode = _ManagementDomainLocalMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 3),
    _ManagementDomainLocalMode_Type()
)
managementDomainLocalMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainLocalMode.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainLocalMode.setDescription("The local VTP mode in this management domain when managementDomainVersionInUse is version1(1) or version2(2). If managementDomainVersionInUse is version3(4), this object has the same value with vtpDatabaseLocalMode of VLAN database type. - 'client' indicates that the local system is acting as a VTP client. - 'server' indicates that the local system is acting as a VTP server. - 'transparent' indicates that the local system does not generate or listen to VTP messages, but forwards messages. This mode can also be set by the device itself when the amount of VLAN information is too large for it to hold in DRAM. - 'off' indicates that the local system does not generate, listen to or forward any VTP messages.")
_ManagementDomainConfigRevNumber_Type = Gauge32
_ManagementDomainConfigRevNumber_Object = MibTableColumn
managementDomainConfigRevNumber = _ManagementDomainConfigRevNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 4),
    _ManagementDomainConfigRevNumber_Type()
)
managementDomainConfigRevNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainConfigRevNumber.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainConfigRevNumber.setDescription("The current Configuration Revision Number as known by the local device for this management domain when managementDomainVersionInUse is version1(1) or version2(2). If managementDomainVersionInUse is version3(4), this object has the same value with vtpDatabaseRevisionNumber of VLAN database type. This value is updated (if necessary) whenever a VTP advertisement is received or generated. When in the 'no management-domain' state, this value is 0.")
_ManagementDomainLastUpdater_Type = IpAddress
_ManagementDomainLastUpdater_Object = MibTableColumn
managementDomainLastUpdater = _ManagementDomainLastUpdater_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 5),
    _ManagementDomainLastUpdater_Type()
)
managementDomainLastUpdater.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainLastUpdater.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainLastUpdater.setDescription("The IP-address (or one of them) of the VTP Server which last updated the Configuration Revision Number, as indicated in the most recently received VTP advertisement for this management domain, when managementDomainVersionInUse is version1(1) or version2(2). If managementDomainVersionInUse is version3(4), this object has the value of 0.0.0.0. Before an advertisement has been received, this value is 0.0.0.0.")
_ManagementDomainLastChange_Type = DateAndTime
_ManagementDomainLastChange_Object = MibTableColumn
managementDomainLastChange = _ManagementDomainLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 6),
    _ManagementDomainLastChange_Type()
)
managementDomainLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainLastChange.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainLastChange.setDescription("The time at which the Configuration Revision Number was (last) increased to its current value, as indicated in the most recently received VTP advertisement for this management domain when managementDomainVersionInUse is not version3(4) or in the most recently received VTP VLAN database advertisement for this management domain when managementDomainVersionInUse is version3(4). The value 0x0000010100000000 indicates that the device which last increased the Configuration Revision Number had no idea of the date/time, or that no advertisement has been received.")
_ManagementDomainRowStatus_Type = RowStatus
_ManagementDomainRowStatus_Object = MibTableColumn
managementDomainRowStatus = _ManagementDomainRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 7),
    _ManagementDomainRowStatus_Type()
)
managementDomainRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainRowStatus.setDescription("The status of this conceptual row.")
_ManagementDomainTftpServer_Type = IpAddress
_ManagementDomainTftpServer_Object = MibTableColumn
managementDomainTftpServer = _ManagementDomainTftpServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 8),
    _ManagementDomainTftpServer_Type()
)
managementDomainTftpServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainTftpServer.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainTftpServer.setDescription("The IP address of a TFTP Server in/from which VTP VLAN information for this management domain is to be stored/retrieved. If the information is being locally stored in NVRAM, this object should take the value 0.0.0.0.")
_ManagementDomainTftpPathname_Type = DisplayString
_ManagementDomainTftpPathname_Object = MibTableColumn
managementDomainTftpPathname = _ManagementDomainTftpPathname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 9),
    _ManagementDomainTftpPathname_Type()
)
managementDomainTftpPathname.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainTftpPathname.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainTftpPathname.setDescription("The complete pathname of the file at the TFTP Server identified by the value of managementDomainTftpServer in/from which VTP VLAN information for this management domain is to be stored/retrieved. If the value of corresponding instance of managementDomainTftpServer is 0.0.0.0, the value of this object is ignored.")


class _ManagementDomainPruningState_Type(Integer32):
    """Custom type managementDomainPruningState based on Integer32"""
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


_ManagementDomainPruningState_Type.__name__ = "Integer32"
_ManagementDomainPruningState_Object = MibTableColumn
managementDomainPruningState = _ManagementDomainPruningState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 10),
    _ManagementDomainPruningState_Type()
)
managementDomainPruningState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainPruningState.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainPruningState.setDescription("An indication of whether VTP pruning is enabled or disabled in this managament domain. This object can only be modified, either when the corresponding instance value of managementDomainVersionInUse is 'version1' or 'version2' and the corresponding instance value of managementDomainLocalMode is 'server', or when the corresponding instance value of managementDomainVersionInUse is 'version3' and the corresponding instance value of managementDomainLocalMode is 'server' or 'client'.")


class _ManagementDomainVersionInUse_Type(Integer32):
    """Custom type managementDomainVersionInUse based on Integer32"""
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
        *(("version1", 1),
          ("version2", 2),
          ("none", 3),
          ("version3", 4))
    )


_ManagementDomainVersionInUse_Type.__name__ = "Integer32"
_ManagementDomainVersionInUse_Object = MibTableColumn
managementDomainVersionInUse = _ManagementDomainVersionInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 11),
    _ManagementDomainVersionInUse_Type()
)
managementDomainVersionInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainVersionInUse.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainVersionInUse.setDescription("The current version of the VTP that is in use by the designated management domain. This object can be set to none(3) only when vtpVersion is none(3).")


class _ManagementDomainPruningStateOper_Type(Integer32):
    """Custom type managementDomainPruningStateOper based on Integer32"""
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


_ManagementDomainPruningStateOper_Type.__name__ = "Integer32"
_ManagementDomainPruningStateOper_Object = MibTableColumn
managementDomainPruningStateOper = _ManagementDomainPruningStateOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 12),
    _ManagementDomainPruningStateOper_Type()
)
managementDomainPruningStateOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainPruningStateOper.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainPruningStateOper.setDescription("Indicates whether VTP pruning is operationally enabled or disabled in this managament domain.")
_ManagementDomainAdminSrcIf_Type = SnmpAdminString
_ManagementDomainAdminSrcIf_Object = MibTableColumn
managementDomainAdminSrcIf = _ManagementDomainAdminSrcIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 13),
    _ManagementDomainAdminSrcIf_Type()
)
managementDomainAdminSrcIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainAdminSrcIf.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainAdminSrcIf.setDescription("The object specifies the interface to be used as the preferred source interface for the VTP IP updater address. A zero length value indicates that a source interface is not specified.")


class _ManagementDomainSourceOnlyMode_Type(TruthValue):
    """Custom type managementDomainSourceOnlyMode based on TruthValue"""
    defaultValue = 2


_ManagementDomainSourceOnlyMode_Type.__name__ = "TruthValue"
_ManagementDomainSourceOnlyMode_Object = MibTableColumn
managementDomainSourceOnlyMode = _ManagementDomainSourceOnlyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 14),
    _ManagementDomainSourceOnlyMode_Type()
)
managementDomainSourceOnlyMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainSourceOnlyMode.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainSourceOnlyMode.setDescription("The object specifies whether to use only the IP address of managementDomainAdminSrcIf as the VTP IP updater address. 'true' indicates to only use the IP address of managementDomainAdminSrcIf as the VTP IP updater address. 'false' indicates to use the IP address of managementDomainAdminSrcIf as the VTP IP updater address if managementDomainAdminSrcIf is configured with an IP address. Otherwise, the first available IP address of the system will be used.")
_ManagementDomainOperSrcIf_Type = SnmpAdminString
_ManagementDomainOperSrcIf_Object = MibTableColumn
managementDomainOperSrcIf = _ManagementDomainOperSrcIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 15),
    _ManagementDomainOperSrcIf_Type()
)
managementDomainOperSrcIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainOperSrcIf.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainOperSrcIf.setDescription("The object indicates the interface used as the preferred source interface for the VTP IP updater address. A zero length string indicates that a source interface is not available.")
_ManagementDomainConfigFile_Type = SnmpAdminString
_ManagementDomainConfigFile_Object = MibTableColumn
managementDomainConfigFile = _ManagementDomainConfigFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 16),
    _ManagementDomainConfigFile_Type()
)
managementDomainConfigFile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    managementDomainConfigFile.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainConfigFile.setDescription("The object specifies the file name where VTP configuration is stored in the format of <filename> or <devices>:[<filename>]. <device> can be (but not limited to): flash, bootflash, slot0, slot1, disk0.")
_ManagementDomainLocalUpdaterType_Type = InetAddressType
_ManagementDomainLocalUpdaterType_Object = MibTableColumn
managementDomainLocalUpdaterType = _ManagementDomainLocalUpdaterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 17),
    _ManagementDomainLocalUpdaterType_Type()
)
managementDomainLocalUpdaterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainLocalUpdaterType.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainLocalUpdaterType.setDescription("The object indicates the type of the Internet address of the preferred source interface for the VTP IP updater. The value of this object is 'unknown' if managementDomainVersionInUse is 'version3' or managementDomainLocalMode is not 'server'.")
_ManagementDomainLocalUpdater_Type = InetAddress
_ManagementDomainLocalUpdater_Object = MibTableColumn
managementDomainLocalUpdater = _ManagementDomainLocalUpdater_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 18),
    _ManagementDomainLocalUpdater_Type()
)
managementDomainLocalUpdater.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainLocalUpdater.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainLocalUpdater.setDescription("The object indicates the Internet address of the preferred source interface for the VTP IP updater.")
_ManagementDomainDeviceID_Type = SnmpAdminString
_ManagementDomainDeviceID_Object = MibTableColumn
managementDomainDeviceID = _ManagementDomainDeviceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 2, 1, 1, 19),
    _ManagementDomainDeviceID_Type()
)
managementDomainDeviceID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    managementDomainDeviceID.setStatus("current")
if mibBuilder.loadTexts:
    managementDomainDeviceID.setDescription("The object indicates a value that uniquely identifies this device within a VTP Domain. The value of this object is zero length string if managementDomainVersionInUse is not 'version3'.")
_VlanInfo_ObjectIdentity = ObjectIdentity
vlanInfo = _VlanInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3)
)
_VtpVlanTable_Object = MibTable
vtpVlanTable = _VtpVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1)
)
if mibBuilder.loadTexts:
    vtpVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanTable.setDescription("This table contains information on the VLANs which currently exist.")
_VtpVlanEntry_Object = MibTableRow
vtpVlanEntry = _VtpVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1)
)
vtpVlanEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
)
if mibBuilder.loadTexts:
    vtpVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEntry.setDescription("Information about one current VLAN. The managementDomainIndex value in the INDEX clause indicates which management domain the VLAN is in.")
_VtpVlanIndex_Type = VlanIndex
_VtpVlanIndex_Object = MibTableColumn
vtpVlanIndex = _VtpVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 1),
    _VtpVlanIndex_Type()
)
vtpVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vtpVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanIndex.setDescription("The VLAN-id of this VLAN on ISL or 802.1q trunks.")


class _VtpVlanState_Type(Integer32):
    """Custom type vtpVlanState based on Integer32"""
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
        *(("operational", 1),
          ("suspended", 2),
          ("mtuTooBigForDevice", 3),
          ("mtuTooBigForTrunk", 4))
    )


_VtpVlanState_Type.__name__ = "Integer32"
_VtpVlanState_Object = MibTableColumn
vtpVlanState = _VtpVlanState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 2),
    _VtpVlanState_Type()
)
vtpVlanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanState.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanState.setDescription("The state of this VLAN. The state 'mtuTooBigForDevice' indicates that this device cannot participate in this VLAN because the VLAN's MTU is larger than the device can support. The state 'mtuTooBigForTrunk' indicates that while this VLAN's MTU is supported by this device, it is too large for one or more of the device's trunk ports.")
_VtpVlanType_Type = VlanType
_VtpVlanType_Object = MibTableColumn
vtpVlanType = _VtpVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 3),
    _VtpVlanType_Type()
)
vtpVlanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanType.setDescription("The type of this VLAN.")


class _VtpVlanName_Type(DisplayString):
    """Custom type vtpVlanName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_VtpVlanName_Type.__name__ = "DisplayString"
_VtpVlanName_Object = MibTableColumn
vtpVlanName = _VtpVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 4),
    _VtpVlanName_Type()
)
vtpVlanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanName.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanName.setDescription("The name of this VLAN. This name is used as the ELAN-name for an ATM LAN-Emulation segment of this VLAN.")


class _VtpVlanMtu_Type(Integer32):
    """Custom type vtpVlanMtu based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1500, 18190),
    )


_VtpVlanMtu_Type.__name__ = "Integer32"
_VtpVlanMtu_Object = MibTableColumn
vtpVlanMtu = _VtpVlanMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 5),
    _VtpVlanMtu_Type()
)
vtpVlanMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanMtu.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanMtu.setDescription("The MTU size on this VLAN, defined as the size of largest MAC-layer (information field portion of the) data frame which can be transmitted on the VLAN.")


class _VtpVlanDot10Said_Type(OctetString):
    """Custom type vtpVlanDot10Said based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_VtpVlanDot10Said_Type.__name__ = "OctetString"
_VtpVlanDot10Said_Object = MibTableColumn
vtpVlanDot10Said = _VtpVlanDot10Said_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 6),
    _VtpVlanDot10Said_Type()
)
vtpVlanDot10Said.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanDot10Said.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanDot10Said.setDescription("The value of the 802.10 SAID field for this VLAN.")


class _VtpVlanRingNumber_Type(Integer32):
    """Custom type vtpVlanRingNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VtpVlanRingNumber_Type.__name__ = "Integer32"
_VtpVlanRingNumber_Object = MibTableColumn
vtpVlanRingNumber = _VtpVlanRingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 7),
    _VtpVlanRingNumber_Type()
)
vtpVlanRingNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanRingNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanRingNumber.setDescription("The ring number of this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of 'fddi' or 'tokenRing' and Source Routing is in use on this VLAN.")


class _VtpVlanBridgeNumber_Type(Integer32):
    """Custom type vtpVlanBridgeNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_VtpVlanBridgeNumber_Type.__name__ = "Integer32"
_VtpVlanBridgeNumber_Object = MibTableColumn
vtpVlanBridgeNumber = _VtpVlanBridgeNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 8),
    _VtpVlanBridgeNumber_Type()
)
vtpVlanBridgeNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanBridgeNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanBridgeNumber.setDescription("The bridge number of the VTP-capable switches for this VLAN. This object is only instantiated for VLANs that are involved with emulating token ring segments.")


class _VtpVlanStpType_Type(Integer32):
    """Custom type vtpVlanStpType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ieee", 1),
          ("ibm", 2),
          ("hybrid", 3))
    )


_VtpVlanStpType_Type.__name__ = "Integer32"
_VtpVlanStpType_Object = MibTableColumn
vtpVlanStpType = _VtpVlanStpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 9),
    _VtpVlanStpType_Type()
)
vtpVlanStpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanStpType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanStpType.setDescription("The type of the Spanning Tree Protocol (STP) running on this VLAN. This object is only instanciated when the value of the corresponding instance of vtpVlanType has a value of 'fddiNet' or 'trNet'. The value returned by this object depends upon the value of the corresponding instance of vtpVlanEditStpType. - 'ieee' indicates IEEE STP is running exclusively. - 'ibm' indicates IBM STP is running exclusively. - 'hybrid' indicates a STP that allows a combination of IEEE and IBM is running. The 'hybrid' STP type results from tokenRing/fddi VLANs that are children of this trNet/fddiNet parent VLAN being configured in a combination of SRT and SRB vtpVlanBridgeTypes while the instance of vtpVlanEditStpType that corresponds to this object is set to 'auto'.")
_VtpVlanParentVlan_Type = VlanIndex
_VtpVlanParentVlan_Object = MibTableColumn
vtpVlanParentVlan = _VtpVlanParentVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 10),
    _VtpVlanParentVlan_Type()
)
vtpVlanParentVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanParentVlan.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanParentVlan.setDescription("The parent VLAN for this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of 'fddi' or 'tokenRing' and Source Routing is in use on this VLAN. The parent VLAN must have a vtpVlanType value of fddiNet(4) or trNet(5), respectively.")
_VtpVlanTranslationalVlan1_Type = VlanIndex
_VtpVlanTranslationalVlan1_Object = MibTableColumn
vtpVlanTranslationalVlan1 = _VtpVlanTranslationalVlan1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 11),
    _VtpVlanTranslationalVlan1_Type()
)
vtpVlanTranslationalVlan1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanTranslationalVlan1.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanTranslationalVlan1.setDescription("A VLAN to which this VLAN is being translational-bridged. If this value and the corresponding instance of vtpVlanTranslationalVlan2 are both zero, then this VLAN is not being translational-bridged.")
_VtpVlanTranslationalVlan2_Type = VlanIndex
_VtpVlanTranslationalVlan2_Object = MibTableColumn
vtpVlanTranslationalVlan2 = _VtpVlanTranslationalVlan2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 12),
    _VtpVlanTranslationalVlan2_Type()
)
vtpVlanTranslationalVlan2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanTranslationalVlan2.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanTranslationalVlan2.setDescription("Another VLAN, i.e., other than that indicated by vtpVlanTranslationalVlan1, to which this VLAN is being translational-bridged. If this value and the corresponding instance of vtpVlanTranslationalVlan1 are both zero, then this VLAN is not being translational-bridged.")


class _VtpVlanBridgeType_Type(Integer32):
    """Custom type vtpVlanBridgeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("srt", 1),
          ("srb", 2))
    )


_VtpVlanBridgeType_Type.__name__ = "Integer32"
_VtpVlanBridgeType_Object = MibTableColumn
vtpVlanBridgeType = _VtpVlanBridgeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 13),
    _VtpVlanBridgeType_Type()
)
vtpVlanBridgeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanBridgeType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanBridgeType.setDescription("The type of the Source Route bridging mode in use on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")


class _VtpVlanAreHopCount_Type(Integer32):
    """Custom type vtpVlanAreHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 13),
    )


_VtpVlanAreHopCount_Type.__name__ = "Integer32"
_VtpVlanAreHopCount_Object = MibTableColumn
vtpVlanAreHopCount = _VtpVlanAreHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 14),
    _VtpVlanAreHopCount_Type()
)
vtpVlanAreHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanAreHopCount.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanAreHopCount.setDescription("The maximum number of bridge hops allowed in All Routes Explorer frames on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")


class _VtpVlanSteHopCount_Type(Integer32):
    """Custom type vtpVlanSteHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 13),
    )


_VtpVlanSteHopCount_Type.__name__ = "Integer32"
_VtpVlanSteHopCount_Object = MibTableColumn
vtpVlanSteHopCount = _VtpVlanSteHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 15),
    _VtpVlanSteHopCount_Type()
)
vtpVlanSteHopCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanSteHopCount.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanSteHopCount.setDescription("The maximum number of bridge hops allowed in Spanning Tree Explorer frames on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")
_VtpVlanIsCRFBackup_Type = TruthValue
_VtpVlanIsCRFBackup_Object = MibTableColumn
vtpVlanIsCRFBackup = _VtpVlanIsCRFBackup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 16),
    _VtpVlanIsCRFBackup_Type()
)
vtpVlanIsCRFBackup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanIsCRFBackup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanIsCRFBackup.setDescription("True if this VLAN is of type trCrf and also is acting as a backup trCrf for the ISL distributed BRF")
_VtpVlanTypeExt_Type = VlanTypeExt
_VtpVlanTypeExt_Object = MibTableColumn
vtpVlanTypeExt = _VtpVlanTypeExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 17),
    _VtpVlanTypeExt_Type()
)
vtpVlanTypeExt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanTypeExt.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanTypeExt.setDescription("The additional type information of this VLAN.")
_VtpVlanIfIndex_Type = InterfaceIndexOrZero
_VtpVlanIfIndex_Object = MibTableColumn
vtpVlanIfIndex = _VtpVlanIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 1, 1, 18),
    _VtpVlanIfIndex_Type()
)
vtpVlanIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanIfIndex.setDescription("The value of the ifIndex corresponding to this VLAN ID. If the VLAN ID does not have its corresponding interface, this object has the value of zero.")
_InternalVlanInfo_ObjectIdentity = ObjectIdentity
internalVlanInfo = _InternalVlanInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 2)
)


class _VtpInternalVlanAllocPolicy_Type(Integer32):
    """Custom type vtpInternalVlanAllocPolicy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascending", 1),
          ("descending", 2))
    )


_VtpInternalVlanAllocPolicy_Type.__name__ = "Integer32"
_VtpInternalVlanAllocPolicy_Object = MibScalar
vtpInternalVlanAllocPolicy = _VtpInternalVlanAllocPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 2, 1),
    _VtpInternalVlanAllocPolicy_Type()
)
vtpInternalVlanAllocPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpInternalVlanAllocPolicy.setStatus("current")
if mibBuilder.loadTexts:
    vtpInternalVlanAllocPolicy.setDescription("The internal VLAN allocation policy. 'ascending' - internal VLANs are allocated starting from a lowwer VLAN ID and upwards. 'descending' - internal VLANs are allocated starting from a higher VLAN ID and downwards.")
_VtpInternalVlanTable_Object = MibTable
vtpInternalVlanTable = _VtpInternalVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 2, 2)
)
if mibBuilder.loadTexts:
    vtpInternalVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpInternalVlanTable.setDescription("A vtpInternalVlanTable entry contains information on an existing internal VLAN. It is internally created by the device for a specific application program and hence owned by the application. It cannot be modified or deleted by (local or network) management.")
_VtpInternalVlanEntry_Object = MibTableRow
vtpInternalVlanEntry = _VtpInternalVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 2, 2, 1)
)
vtpInternalVlanEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
)
if mibBuilder.loadTexts:
    vtpInternalVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpInternalVlanEntry.setDescription("Information about one current internal VLAN.")
_VtpInternalVlanOwner_Type = SnmpAdminString
_VtpInternalVlanOwner_Object = MibTableColumn
vtpInternalVlanOwner = _VtpInternalVlanOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 3, 2, 2, 1, 1),
    _VtpInternalVlanOwner_Type()
)
vtpInternalVlanOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpInternalVlanOwner.setStatus("current")
if mibBuilder.loadTexts:
    vtpInternalVlanOwner.setDescription("The program name of the internal VLAN's owner application. This internal VLAN is allocated by the device specifically for this application and no one else could create, modify or delete this VLAN.")
_VlanEdit_ObjectIdentity = ObjectIdentity
vlanEdit = _VlanEdit_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4)
)
_VtpEditControlTable_Object = MibTable
vtpEditControlTable = _VtpEditControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1)
)
if mibBuilder.loadTexts:
    vtpEditControlTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpEditControlTable.setDescription("This table provides the means to control the editing of the VLANs for a particular management domain. Each and every entry in this table augments its corresponding entry in the managementDomainTable; thus, an entry in this table is created/deleted only as a by-product of creating/deleting an entry in the managementDomainTable.")
_VtpEditControlEntry_Object = MibTableRow
vtpEditControlEntry = _VtpEditControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    vtpEditControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpEditControlEntry.setDescription("Control information for editing the VLANs in one management domain.")


class _VtpVlanEditOperation_Type(Integer32):
    """Custom type vtpVlanEditOperation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("copy", 2),
          ("apply", 3),
          ("release", 4),
          ("restartTimer", 5))
    )


_VtpVlanEditOperation_Type.__name__ = "Integer32"
_VtpVlanEditOperation_Object = MibTableColumn
vtpVlanEditOperation = _VtpVlanEditOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1, 1),
    _VtpVlanEditOperation_Type()
)
vtpVlanEditOperation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditOperation.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditOperation.setDescription("This object always has the value 'none' when read. When written, each value causes the appropriate action: 'copy' - causes the creation of rows in the vtpVlanEditTable exactly corresponding to the current global VLAN information for this management domain. If the Edit Buffer (for this management domain) is not currently empty, a copy operation fails. A successful copy operation starts the deadman-timer. 'apply' - first performs a consistent check on the the modified information contained in the Edit Buffer, and if consistent, then tries to instanciate the modified information as the new global VLAN information. Note that an empty Edit Buffer (for the management domain) would always result in an inconsistency since the default VLANs are required to be present. 'release' - flushes the Edit Buffer (for this management domain), clears the Owner information, and aborts the deadman-timer. A release is generated automatically if the deadman-timer ever expires. 'restartTimer' - restarts the deadman-timer. 'none' - no operation is performed.")


class _VtpVlanApplyStatus_Type(Integer32):
    """Custom type vtpVlanApplyStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("inProgress", 1),
          ("succeeded", 2),
          ("configNumberError", 3),
          ("inconsistentEdit", 4),
          ("tooBig", 5),
          ("localNVStoreFail", 6),
          ("remoteNVStoreFail", 7),
          ("editBufferEmpty", 8),
          ("someOtherError", 9),
          ("notPrimaryServer", 10))
    )


_VtpVlanApplyStatus_Type.__name__ = "Integer32"
_VtpVlanApplyStatus_Object = MibTableColumn
vtpVlanApplyStatus = _VtpVlanApplyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1, 2),
    _VtpVlanApplyStatus_Type()
)
vtpVlanApplyStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanApplyStatus.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanApplyStatus.setDescription("The current status of an 'apply' operation to instanciate the Edit Buffer as the new global VLAN information (for this management domain). If no apply is currently active, the status represented is that of the most recently completed apply. The possible values are: inProgress - 'apply' operation in progress; succeeded - the 'apply' was successful (this value is also used when no apply has been invoked since the last time the local system restarted); configNumberError - the apply failed because the value of vtpVlanEditConfigRevNumber was less or equal to the value of current value of managementDomainConfigRevNumber; inconsistentEdit - the apply failed because the modified information was not self-consistent; tooBig - the apply failed because the modified information was too large to fit in this VTP Server's non-volatile storage location; localNVStoreFail - the apply failed in trying to store the new information in a local non-volatile storage location; remoteNVStoreFail - the apply failed in trying to store the new information in a remote non-volatile storage location; editBufferEmpty - the apply failed because the Edit Buffer was empty (for this management domain). someOtherError - the apply failed for some other reason (e.g., insufficient memory). notPrimaryServer - the apply failed because the local device is not a VTP primary server for VLAN database type when managementDomainVersionInUse is version3(4).")
_VtpVlanEditBufferOwner_Type = OwnerString
_VtpVlanEditBufferOwner_Object = MibTableColumn
vtpVlanEditBufferOwner = _VtpVlanEditBufferOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1, 3),
    _VtpVlanEditBufferOwner_Type()
)
vtpVlanEditBufferOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditBufferOwner.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditBufferOwner.setDescription("The management station which is currently using the Edit Buffer for this management domain. When the Edit Buffer for a management domain is not currently in use, the value of this object is the zero-length string. Note that it is also the zero-length string if a manager fails to set this object when invoking a copy operation.")
_VtpVlanEditConfigRevNumber_Type = Gauge32
_VtpVlanEditConfigRevNumber_Object = MibTableColumn
vtpVlanEditConfigRevNumber = _VtpVlanEditConfigRevNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1, 4),
    _VtpVlanEditConfigRevNumber_Type()
)
vtpVlanEditConfigRevNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditConfigRevNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditConfigRevNumber.setDescription("The Configuration Revision Number to be used for the next apply operation. This value is initialized (by the agent) on a copy operation to be one greater than the value of managementDomainConfigRevNumber. On an apply, if the number is less or equal to the value of managementDomainConfigRevNumber, then the apply fails. The value can be modified (increased) by network management before an apply to ensure that an apply does not fail for this reason. This object is used to allow management control over whether a configuration revision received via a VTP advertisement after a copy operation but before the succeeding apply operation is lost by being overwritten by the (local) edit operation. By default, the apply operation will fail in this situation. By increasing this object's value after the copy but before the apply, management can control whether the apply is to succeed (with the update via VTP advertisement being lost).")
_VtpVlanEditModifiedVlan_Type = VlanIndex
_VtpVlanEditModifiedVlan_Object = MibTableColumn
vtpVlanEditModifiedVlan = _VtpVlanEditModifiedVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 1, 1, 5),
    _VtpVlanEditModifiedVlan_Type()
)
vtpVlanEditModifiedVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanEditModifiedVlan.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditModifiedVlan.setDescription("The VLAN-id of the modified VLAN in the Edit Buffer. If the object has the value of zero, any VLAN can be edited. If the value of the object is not zero, only this VLAN can be edited. The object's value is reset to zero after a successful 'apply' operation or a 'release' operation. This object is only supported for devices which allow only one VLAN editing for each 'apply' operation. For devices which allow multiple VLAN editing for each 'apply' operation, this object is not supported.")
_VtpVlanEditTable_Object = MibTable
vtpVlanEditTable = _VtpVlanEditTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2)
)
if mibBuilder.loadTexts:
    vtpVlanEditTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditTable.setDescription("The table which contains the information in the Edit Buffers, one Edit Buffer per management domain. The information for a particular management domain is initialized, by a 'copy' operation, to be the current global VLAN information for that management domain. After initialization, editing can be performed to add VLANs, delete VLANs, or modify their global parameters. The information as modified through editing is local to this Edit Buffer. An apply operation using the vtpVlanEditOperation object is necessary to instanciate the modified information as the new global VLAN information for that management domain. To use the Edit Buffer, a manager acts as follows: 1. ensures the Edit Buffer for a management domain is empty, i.e., there are no rows in this table for this management domain. 2. issues a SNMP set operation which sets vtpVlanEditOperation to 'copy', and vtpVlanEditBufferOwner to its own identifier (e.g., its own IP address). 3. if this set operation is successful, proceeds to edit the information in the vtpVlanEditTable. 4. if and when the edited information is to be instantiated, issues a SNMP set operation which sets vtpVlanEditOperation to 'apply'. 5. issues retrieval requests to obtain the value of vtpVlanApplyStatus, until the result of the apply is determined. 6. releases the Edit Buffer by issuing a SNMP set operation which sets vtpVlanEditOperation to 'release'. Note that the information contained in this table is not saved across agent reboots.")
_VtpVlanEditEntry_Object = MibTableRow
vtpVlanEditEntry = _VtpVlanEditEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1)
)
vtpVlanEditEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanEditIndex"),
)
if mibBuilder.loadTexts:
    vtpVlanEditEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditEntry.setDescription("Information about one VLAN in the Edit Buffer for a particular management domain.")
_VtpVlanEditIndex_Type = VlanIndex
_VtpVlanEditIndex_Object = MibTableColumn
vtpVlanEditIndex = _VtpVlanEditIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 1),
    _VtpVlanEditIndex_Type()
)
vtpVlanEditIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vtpVlanEditIndex.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditIndex.setDescription("The VLAN-id which this VLAN would have on ISL or 802.1q trunks.")


class _VtpVlanEditState_Type(Integer32):
    """Custom type vtpVlanEditState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("operational", 1),
          ("suspended", 2))
    )


_VtpVlanEditState_Type.__name__ = "Integer32"
_VtpVlanEditState_Object = MibTableColumn
vtpVlanEditState = _VtpVlanEditState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 2),
    _VtpVlanEditState_Type()
)
vtpVlanEditState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditState.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditState.setDescription("The state which this VLAN would have.")


class _VtpVlanEditType_Type(VlanType):
    """Custom type vtpVlanEditType based on VlanType"""
    defaultValue = 1


_VtpVlanEditType_Type.__name__ = "VlanType"
_VtpVlanEditType_Object = MibTableColumn
vtpVlanEditType = _VtpVlanEditType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 3),
    _VtpVlanEditType_Type()
)
vtpVlanEditType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditType.setDescription("The type which this VLAN would have. An implementation may restrict access to this object.")


class _VtpVlanEditName_Type(DisplayString):
    """Custom type vtpVlanEditName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_VtpVlanEditName_Type.__name__ = "DisplayString"
_VtpVlanEditName_Object = MibTableColumn
vtpVlanEditName = _VtpVlanEditName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 4),
    _VtpVlanEditName_Type()
)
vtpVlanEditName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditName.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditName.setDescription("The name which this VLAN would have. This name would be used as the ELAN-name for an ATM LAN-Emulation segment of this VLAN. An implementation may restrict access to this object.")


class _VtpVlanEditMtu_Type(Integer32):
    """Custom type vtpVlanEditMtu based on Integer32"""
    defaultValue = 1500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1500, 18190),
    )


_VtpVlanEditMtu_Type.__name__ = "Integer32"
_VtpVlanEditMtu_Object = MibTableColumn
vtpVlanEditMtu = _VtpVlanEditMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 5),
    _VtpVlanEditMtu_Type()
)
vtpVlanEditMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditMtu.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditMtu.setDescription("The MTU size which this VLAN would have, defined as the size of largest MAC-layer (information field portion of the) data frame which can be transmitted on the VLAN. An implementation may restrict access to this object.")


class _VtpVlanEditDot10Said_Type(OctetString):
    """Custom type vtpVlanEditDot10Said based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_VtpVlanEditDot10Said_Type.__name__ = "OctetString"
_VtpVlanEditDot10Said_Object = MibTableColumn
vtpVlanEditDot10Said = _VtpVlanEditDot10Said_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 6),
    _VtpVlanEditDot10Said_Type()
)
vtpVlanEditDot10Said.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditDot10Said.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditDot10Said.setDescription("The value of the 802.10 SAID field which would be used for this VLAN. An implementation may restrict access to this object.")


class _VtpVlanEditRingNumber_Type(Integer32):
    """Custom type vtpVlanEditRingNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VtpVlanEditRingNumber_Type.__name__ = "Integer32"
_VtpVlanEditRingNumber_Object = MibTableColumn
vtpVlanEditRingNumber = _VtpVlanEditRingNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 7),
    _VtpVlanEditRingNumber_Type()
)
vtpVlanEditRingNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditRingNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditRingNumber.setDescription("The ring number which would be used for this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of 'fddi' or 'tokenRing' and Source Routing is in use on this VLAN.")


class _VtpVlanEditBridgeNumber_Type(Integer32):
    """Custom type vtpVlanEditBridgeNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_VtpVlanEditBridgeNumber_Type.__name__ = "Integer32"
_VtpVlanEditBridgeNumber_Object = MibTableColumn
vtpVlanEditBridgeNumber = _VtpVlanEditBridgeNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 8),
    _VtpVlanEditBridgeNumber_Type()
)
vtpVlanEditBridgeNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditBridgeNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditBridgeNumber.setDescription("The bridge number of the VTP-capable switches which would be used for this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of fddiNet(4) or trNet(5).")


class _VtpVlanEditStpType_Type(Integer32):
    """Custom type vtpVlanEditStpType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ieee", 1),
          ("ibm", 2),
          ("auto", 3))
    )


_VtpVlanEditStpType_Type.__name__ = "Integer32"
_VtpVlanEditStpType_Object = MibTableColumn
vtpVlanEditStpType = _VtpVlanEditStpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 9),
    _VtpVlanEditStpType_Type()
)
vtpVlanEditStpType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditStpType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditStpType.setDescription("The type of the Spanning Tree Protocol which would be running on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of fddiNet(4) or trNet(5). If 'ieee' is selected, the STP that runs will be IEEE. If 'ibm' is selected, the STP that runs will be IBM. If 'auto' is selected, the STP that runs will be dependant on the values of vtpVlanEditBridgeType for all children tokenRing/fddi type VLANs. This will result in a 'hybrid' STP (see vtpVlanStpType).")
_VtpVlanEditParentVlan_Type = VlanIndex
_VtpVlanEditParentVlan_Object = MibTableColumn
vtpVlanEditParentVlan = _VtpVlanEditParentVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 10),
    _VtpVlanEditParentVlan_Type()
)
vtpVlanEditParentVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditParentVlan.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditParentVlan.setDescription("The VLAN index of the VLAN which would be the parent for this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of 'fddi' or 'tokenRing' and Source Routing is in use on this VLAN. The parent VLAN must have a vtpVlanEditType value of fddiNet(4) or trNet(5), respectively.")
_VtpVlanEditRowStatus_Type = RowStatus
_VtpVlanEditRowStatus_Object = MibTableColumn
vtpVlanEditRowStatus = _VtpVlanEditRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 11),
    _VtpVlanEditRowStatus_Type()
)
vtpVlanEditRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditRowStatus.setDescription("The status of this row. Any and all columnar objects in an existing row can be modified irrespective of the status of the row. A row is not qualified for activation until instances of at least its vtpVlanEditType, vtpVlanEditName and vtpVlanEditDot10Said columns have appropriate values. The management station should endeavor to make all rows consistent in the table before 'apply'ing the buffer. An inconsistent entry in the table will cause the entire buffer to be rejected with the vtpVlanApplyStatus object set to the appropriate error value.")


class _VtpVlanEditTranslationalVlan1_Type(VlanIndex):
    """Custom type vtpVlanEditTranslationalVlan1 based on VlanIndex"""
    defaultValue = 0


_VtpVlanEditTranslationalVlan1_Type.__name__ = "VlanIndex"
_VtpVlanEditTranslationalVlan1_Object = MibTableColumn
vtpVlanEditTranslationalVlan1 = _VtpVlanEditTranslationalVlan1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 12),
    _VtpVlanEditTranslationalVlan1_Type()
)
vtpVlanEditTranslationalVlan1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditTranslationalVlan1.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditTranslationalVlan1.setDescription("A VLAN to which this VLAN would be translational-bridged. If this value and the corresponding instance of vtpVlanTranslationalVlan2 are both zero, then this VLAN would not be translational-bridged. An implementation may restrict access to this object.")


class _VtpVlanEditTranslationalVlan2_Type(VlanIndex):
    """Custom type vtpVlanEditTranslationalVlan2 based on VlanIndex"""
    defaultValue = 0


_VtpVlanEditTranslationalVlan2_Type.__name__ = "VlanIndex"
_VtpVlanEditTranslationalVlan2_Object = MibTableColumn
vtpVlanEditTranslationalVlan2 = _VtpVlanEditTranslationalVlan2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 13),
    _VtpVlanEditTranslationalVlan2_Type()
)
vtpVlanEditTranslationalVlan2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditTranslationalVlan2.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditTranslationalVlan2.setDescription("Another VLAN, i.e., other than that indicated by vtpVlanEditTranslationalVlan1, to which this VLAN would be translational-bridged. If this value and the corresponding instance of vtpVlanTranslationalVlan1 are both zero, then this VLAN would not be translational-bridged. An implementation may restrict access to this object.")


class _VtpVlanEditBridgeType_Type(Integer32):
    """Custom type vtpVlanEditBridgeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("srt", 1),
          ("srb", 2))
    )


_VtpVlanEditBridgeType_Type.__name__ = "Integer32"
_VtpVlanEditBridgeType_Object = MibTableColumn
vtpVlanEditBridgeType = _VtpVlanEditBridgeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 14),
    _VtpVlanEditBridgeType_Type()
)
vtpVlanEditBridgeType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditBridgeType.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditBridgeType.setDescription("The type of Source Route bridging mode which would be in use on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")


class _VtpVlanEditAreHopCount_Type(Integer32):
    """Custom type vtpVlanEditAreHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 13),
    )


_VtpVlanEditAreHopCount_Type.__name__ = "Integer32"
_VtpVlanEditAreHopCount_Object = MibTableColumn
vtpVlanEditAreHopCount = _VtpVlanEditAreHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 15),
    _VtpVlanEditAreHopCount_Type()
)
vtpVlanEditAreHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditAreHopCount.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditAreHopCount.setDescription("The maximum number of bridge hops allowed in All Routes Explorer frames on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")


class _VtpVlanEditSteHopCount_Type(Integer32):
    """Custom type vtpVlanEditSteHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 13),
    )


_VtpVlanEditSteHopCount_Type.__name__ = "Integer32"
_VtpVlanEditSteHopCount_Object = MibTableColumn
vtpVlanEditSteHopCount = _VtpVlanEditSteHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 16),
    _VtpVlanEditSteHopCount_Type()
)
vtpVlanEditSteHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditSteHopCount.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditSteHopCount.setDescription("The maximum number of bridge hops allowed in Spanning Tree Explorer frames on this VLAN. This object is only instantiated when the value of the corresponding instance of vtpVlanType has a value of fddi(2) or tokenRing(3) and Source Routing is in use on this VLAN.")
_VtpVlanEditIsCRFBackup_Type = TruthValue
_VtpVlanEditIsCRFBackup_Object = MibTableColumn
vtpVlanEditIsCRFBackup = _VtpVlanEditIsCRFBackup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 17),
    _VtpVlanEditIsCRFBackup_Type()
)
vtpVlanEditIsCRFBackup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditIsCRFBackup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditIsCRFBackup.setDescription("True if this VLAN is of type trCrf and also is acting as a backup trCrf for the ISL distributed BRF. This object is only instantiated when the value of the corresponding instance of vtpVlanEditType has a value of tokenRing(3).")
_VtpVlanEditTypeExt_Type = VlanTypeExt
_VtpVlanEditTypeExt_Object = MibTableColumn
vtpVlanEditTypeExt = _VtpVlanEditTypeExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 18),
    _VtpVlanEditTypeExt_Type()
)
vtpVlanEditTypeExt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpVlanEditTypeExt.setStatus("deprecated")
if mibBuilder.loadTexts:
    vtpVlanEditTypeExt.setDescription("The additional type information of this VLAN. vtpVlanEditTypeExt object is superseded by vtpVlanEditTypeExt2.")
_VtpVlanEditTypeExt2_Type = VlanTypeExt
_VtpVlanEditTypeExt2_Object = MibTableColumn
vtpVlanEditTypeExt2 = _VtpVlanEditTypeExt2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 2, 1, 19),
    _VtpVlanEditTypeExt2_Type()
)
vtpVlanEditTypeExt2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlanEditTypeExt2.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanEditTypeExt2.setDescription("The additional type information of this VLAN. The VlanTypeExt TC specifies which bits may be written by a management application. The agent should provide a default value.")
_VtpVlanLocalShutdownTable_Object = MibTable
vtpVlanLocalShutdownTable = _VtpVlanLocalShutdownTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 3)
)
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownTable.setDescription("Ths table contains the VLAN local shutdown information within management domain.")
_VtpVlanLocalShutdownEntry_Object = MibTableRow
vtpVlanLocalShutdownEntry = _VtpVlanLocalShutdownEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 3, 1)
)
vtpVlanLocalShutdownEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
)
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownEntry.setDescription("An entry containing VLAN local shutdown information for a particular VLAN in the management domain. An entry is created if a VLAN which supports local shutdown has been created. An entry is deleted if a VLAN which supports local shutdown has been removed.")


class _VtpVlanLocalShutdown_Type(Integer32):
    """Custom type vtpVlanLocalShutdown based on Integer32"""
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


_VtpVlanLocalShutdown_Type.__name__ = "Integer32"
_VtpVlanLocalShutdown_Object = MibTableColumn
vtpVlanLocalShutdown = _VtpVlanLocalShutdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 4, 3, 1, 1),
    _VtpVlanLocalShutdown_Type()
)
vtpVlanLocalShutdown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpVlanLocalShutdown.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanLocalShutdown.setDescription("The object specifies the VLAN local shutdown state.")
_VtpStats_ObjectIdentity = ObjectIdentity
vtpStats = _VtpStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5)
)
_VtpStatsTable_Object = MibTable
vtpStatsTable = _VtpStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1)
)
if mibBuilder.loadTexts:
    vtpStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpStatsTable.setDescription("A table of VTP statistics.")
_VtpStatsEntry_Object = MibTableRow
vtpStatsEntry = _VtpStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1)
)
if mibBuilder.loadTexts:
    vtpStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpStatsEntry.setDescription("VTP statistics for one management domain.")
_VtpInSummaryAdverts_Type = Counter32
_VtpInSummaryAdverts_Object = MibTableColumn
vtpInSummaryAdverts = _VtpInSummaryAdverts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 1),
    _VtpInSummaryAdverts_Type()
)
vtpInSummaryAdverts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpInSummaryAdverts.setStatus("current")
if mibBuilder.loadTexts:
    vtpInSummaryAdverts.setDescription("The total number of VTP Summary Adverts received for this management domain.")
_VtpInSubsetAdverts_Type = Counter32
_VtpInSubsetAdverts_Object = MibTableColumn
vtpInSubsetAdverts = _VtpInSubsetAdverts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 2),
    _VtpInSubsetAdverts_Type()
)
vtpInSubsetAdverts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpInSubsetAdverts.setStatus("current")
if mibBuilder.loadTexts:
    vtpInSubsetAdverts.setDescription("The total number of VTP Subset Adverts received for this management domain.")
_VtpInAdvertRequests_Type = Counter32
_VtpInAdvertRequests_Object = MibTableColumn
vtpInAdvertRequests = _VtpInAdvertRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 3),
    _VtpInAdvertRequests_Type()
)
vtpInAdvertRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpInAdvertRequests.setStatus("current")
if mibBuilder.loadTexts:
    vtpInAdvertRequests.setDescription("The total number of VTP Advert Requests received for this management domain.")
_VtpOutSummaryAdverts_Type = Counter32
_VtpOutSummaryAdverts_Object = MibTableColumn
vtpOutSummaryAdverts = _VtpOutSummaryAdverts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 4),
    _VtpOutSummaryAdverts_Type()
)
vtpOutSummaryAdverts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpOutSummaryAdverts.setStatus("current")
if mibBuilder.loadTexts:
    vtpOutSummaryAdverts.setDescription("The total number of VTP Summary Adverts sent for this management domain.")
_VtpOutSubsetAdverts_Type = Counter32
_VtpOutSubsetAdverts_Object = MibTableColumn
vtpOutSubsetAdverts = _VtpOutSubsetAdverts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 5),
    _VtpOutSubsetAdverts_Type()
)
vtpOutSubsetAdverts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpOutSubsetAdverts.setStatus("current")
if mibBuilder.loadTexts:
    vtpOutSubsetAdverts.setDescription("The total number of VTP Subset Adverts sent for this management domain.")
_VtpOutAdvertRequests_Type = Counter32
_VtpOutAdvertRequests_Object = MibTableColumn
vtpOutAdvertRequests = _VtpOutAdvertRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 6),
    _VtpOutAdvertRequests_Type()
)
vtpOutAdvertRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpOutAdvertRequests.setStatus("current")
if mibBuilder.loadTexts:
    vtpOutAdvertRequests.setDescription("The total number of VTP Advert Requests sent for this management domain.")
_VtpConfigRevNumberErrors_Type = Counter32
_VtpConfigRevNumberErrors_Object = MibTableColumn
vtpConfigRevNumberErrors = _VtpConfigRevNumberErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 7),
    _VtpConfigRevNumberErrors_Type()
)
vtpConfigRevNumberErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpConfigRevNumberErrors.setStatus("current")
if mibBuilder.loadTexts:
    vtpConfigRevNumberErrors.setDescription("The number of occurrences of configuration revision number errors for this management domain. A configuration revision number error occurs when a device receives a VTP advertisement for which: - the advertisement's Configuration Revision Number is the same as the current locally-held value, and - the advertisement's digest value is different from the current locally-held value.")
_VtpConfigDigestErrors_Type = Counter32
_VtpConfigDigestErrors_Object = MibTableColumn
vtpConfigDigestErrors = _VtpConfigDigestErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 5, 1, 1, 8),
    _VtpConfigDigestErrors_Type()
)
vtpConfigDigestErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpConfigDigestErrors.setStatus("current")
if mibBuilder.loadTexts:
    vtpConfigDigestErrors.setDescription("The number of occurrences of configuration digest errors for this management domain. A configuration digest error occurs when a device receives a VTP advertisement for which: - the advertisement's Configuration Revision Number is greater than the current locally-held value, and - the advertisement's digest value computed by the receiving device does not match the checksum in the summary advertisement that was received earlier. This can happen, for example, if there is a mismatch in VTP passwords between the VTP devices.")
_VlanTrunkPorts_ObjectIdentity = ObjectIdentity
vlanTrunkPorts = _VlanTrunkPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6)
)
_VlanTrunkPortTable_Object = MibTable
vlanTrunkPortTable = _VlanTrunkPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1)
)
if mibBuilder.loadTexts:
    vlanTrunkPortTable.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortTable.setDescription("The table containing information on the local system's VLAN trunk ports.")
_VlanTrunkPortEntry_Object = MibTableRow
vlanTrunkPortEntry = _VlanTrunkPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1)
)
vlanTrunkPortEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "vlanTrunkPortIfIndex"),
)
if mibBuilder.loadTexts:
    vlanTrunkPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortEntry.setDescription("Information about one trunk port.")
_VlanTrunkPortIfIndex_Type = InterfaceIndex
_VlanTrunkPortIfIndex_Object = MibTableColumn
vlanTrunkPortIfIndex = _VlanTrunkPortIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 1),
    _VlanTrunkPortIfIndex_Type()
)
vlanTrunkPortIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vlanTrunkPortIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortIfIndex.setDescription("The value of ifIndex for the interface corresponding to this trunk port.")
_VlanTrunkPortManagementDomain_Type = ManagementDomainIndex
_VlanTrunkPortManagementDomain_Object = MibTableColumn
vlanTrunkPortManagementDomain = _VlanTrunkPortManagementDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 2),
    _VlanTrunkPortManagementDomain_Type()
)
vlanTrunkPortManagementDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortManagementDomain.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortManagementDomain.setDescription("The value of managementDomainIndex for the management domain on this trunk port. Devices which support only one management domain will support this object read-only.")


class _VlanTrunkPortEncapsulationType_Type(Integer32):
    """Custom type vlanTrunkPortEncapsulationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("isl", 1),
          ("dot10", 2),
          ("lane", 3),
          ("dot1Q", 4),
          ("negotiate", 5))
    )


_VlanTrunkPortEncapsulationType_Type.__name__ = "Integer32"
_VlanTrunkPortEncapsulationType_Object = MibTableColumn
vlanTrunkPortEncapsulationType = _VlanTrunkPortEncapsulationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 3),
    _VlanTrunkPortEncapsulationType_Type()
)
vlanTrunkPortEncapsulationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortEncapsulationType.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortEncapsulationType.setDescription("The type of VLAN encapsulation desired to be used on this trunk port. It is either a particular type, or 'negotiate' meaning whatever type results from the negotiation. negotiate(5) is not allowed if the port does not support negotiation or if its vlanTrunkPortDynamicState is set to on(1) or onNoNegotiate(5). Whether writing to this object in order to modify the encapsulation is supported is both device and interface specific.")


class _VlanTrunkPortVlansEnabled_Type(OctetString):
    """Custom type vlanTrunkPortVlansEnabled based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_VlanTrunkPortVlansEnabled_Type.__name__ = "OctetString"
_VlanTrunkPortVlansEnabled_Object = MibTableColumn
vlanTrunkPortVlansEnabled = _VlanTrunkPortVlansEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 4),
    _VlanTrunkPortVlansEnabled_Type()
)
vlanTrunkPortVlansEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled.setDescription("A string of octets containing one bit per VLAN in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is enabled for sending and receiving frames on that VLAN; if the bit is set to '0', then the system is disabled from sending and receiving frames on that VLAN. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")
_VlanTrunkPortNativeVlan_Type = VlanIndex
_VlanTrunkPortNativeVlan_Object = MibTableColumn
vlanTrunkPortNativeVlan = _VlanTrunkPortNativeVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 5),
    _VlanTrunkPortNativeVlan_Type()
)
vlanTrunkPortNativeVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortNativeVlan.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortNativeVlan.setDescription("The VlanIndex of the VLAN which is represented by native frames on this trunk port. For trunk ports not supporting the sending and receiving of native frames, this value should be set to zero.")
_VlanTrunkPortRowStatus_Type = RowStatus
_VlanTrunkPortRowStatus_Object = MibTableColumn
vlanTrunkPortRowStatus = _VlanTrunkPortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 6),
    _VlanTrunkPortRowStatus_Type()
)
vlanTrunkPortRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortRowStatus.setDescription("The status of this row. In some circumstances, the creation of a row in this table is needed to enable the appropriate trunking/tagging protocol on the port, to enable the use of VTP on the port, and to assign the port to the appropriate management domain. In other circumstances, rows in this table will be created as a by-product of other operations.")
_VlanTrunkPortInJoins_Type = Counter32
_VlanTrunkPortInJoins_Object = MibTableColumn
vlanTrunkPortInJoins = _VlanTrunkPortInJoins_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 7),
    _VlanTrunkPortInJoins_Type()
)
vlanTrunkPortInJoins.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortInJoins.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortInJoins.setDescription("The number of VTP Join messages received on this trunk port.")
_VlanTrunkPortOutJoins_Type = Counter32
_VlanTrunkPortOutJoins_Object = MibTableColumn
vlanTrunkPortOutJoins = _VlanTrunkPortOutJoins_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 8),
    _VlanTrunkPortOutJoins_Type()
)
vlanTrunkPortOutJoins.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortOutJoins.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortOutJoins.setDescription("The number of VTP Join messages sent on this trunk port.")
_VlanTrunkPortOldAdverts_Type = Counter32
_VlanTrunkPortOldAdverts_Object = MibTableColumn
vlanTrunkPortOldAdverts = _VlanTrunkPortOldAdverts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 9),
    _VlanTrunkPortOldAdverts_Type()
)
vlanTrunkPortOldAdverts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortOldAdverts.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortOldAdverts.setDescription("The number of VTP Advertisement messages which indicated the sender does not support VLAN-pruning received on this trunk port.")


class _VlanTrunkPortVlansPruningEligible_Type(OctetString):
    """Custom type vlanTrunkPortVlansPruningEligible based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_VlanTrunkPortVlansPruningEligible_Type.__name__ = "OctetString"
_VlanTrunkPortVlansPruningEligible_Object = MibTableColumn
vlanTrunkPortVlansPruningEligible = _VlanTrunkPortVlansPruningEligible_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 10),
    _VlanTrunkPortVlansPruningEligible_Type()
)
vlanTrunkPortVlansPruningEligible.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansPruningEligible.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansPruningEligible.setDescription("A string of octets containing one bit per VLAN in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is permitted to prune that VLAN on this trunk port; if the bit is set to '0', then the system must not prune that VLAN on this trunk port. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VlanTrunkPortVlansXmitJoined_Type(OctetString):
    """Custom type vlanTrunkPortVlansXmitJoined based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_VlanTrunkPortVlansXmitJoined_Type.__name__ = "OctetString"
_VlanTrunkPortVlansXmitJoined_Object = MibTableColumn
vlanTrunkPortVlansXmitJoined = _VlanTrunkPortVlansXmitJoined_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 11),
    _VlanTrunkPortVlansXmitJoined_Type()
)
vlanTrunkPortVlansXmitJoined.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined.setDescription("A string of octets containing one bit per VLAN in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then this VLAN is presently being forwarded on this trunk port, i.e., it is not pruned; if the bit is set to '0', then this VLAN is presently not being forwarded on this trunk port, either because it is pruned or for some other reason.")


class _VlanTrunkPortVlansRcvJoined_Type(OctetString):
    """Custom type vlanTrunkPortVlansRcvJoined based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(128, 128),
    )
    fixed_length = 128


_VlanTrunkPortVlansRcvJoined_Type.__name__ = "OctetString"
_VlanTrunkPortVlansRcvJoined_Object = MibTableColumn
vlanTrunkPortVlansRcvJoined = _VlanTrunkPortVlansRcvJoined_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 12),
    _VlanTrunkPortVlansRcvJoined_Type()
)
vlanTrunkPortVlansRcvJoined.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined.setDescription("A string of octets containing one bit per VLAN in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local switch is currently sending joins for this VLAN on this trunk port, i.e., it is asking to receive frames for this VLAN; if the bit is set to '0', then the local switch is not currently sending joins for this VLAN on this trunk port.")


class _VlanTrunkPortDynamicState_Type(Integer32):
    """Custom type vlanTrunkPortDynamicState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("desirable", 3),
          ("auto", 4),
          ("onNoNegotiate", 5))
    )


_VlanTrunkPortDynamicState_Type.__name__ = "Integer32"
_VlanTrunkPortDynamicState_Object = MibTableColumn
vlanTrunkPortDynamicState = _VlanTrunkPortDynamicState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 13),
    _VlanTrunkPortDynamicState_Type()
)
vlanTrunkPortDynamicState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicState.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicState.setDescription("For devices that allows dynamic determination of whether a link between two switches should be a trunk or not, this object allows the operator to mandate the behavior of that dynamic mechanism. on(1) dictates that the interface will always be a trunk. This is the value for static entries (those that show no dynamic behavior). If the negotiation is supported on this port, negotiation will take place with the far end to attempt to bring the far end into trunking state. off(2) allows an operator to specify that the specified interface is never to be trunk, regardless of any dynamic mechanisms to the contrary. This value is useful for overriding the default behavior of some switches. If the negotiation is supported on this port, negotiation will take place with the far end to attempt on the link to bring the far end into non-trunking state. desirable(3) is used to indicate that it is desirable for the interface to become a trunk. The device will initiate any negotiation necessary to become a trunk but will not become a trunk unless it receives confirmation from the far end on the link. auto(4) is used to indicate that the interface is capable and willing to become a trunk but will not initiate trunking negotiations. The far end on the link are required to either start negotiations or start sending encapsulated packets, on which event the specified interface will become a trunk. onNoNegotiate(5) is used to indicate that the interface is permanently set to be a trunk, and no negotiation takes place with the far end on the link to ensure consistent operation. This is similar to on(1) except no negotiation takes place with the far end. If the port does not support negotiation or its vlanTrunkPortEncapsulationType is set to negotiate(5), onNoNegotiate(5) is not allowed. Devices that do no support dynamic determination (for just a particular interface, encapsulation or for the whole device) need only support the 'on', and 'off' values.")


class _VlanTrunkPortDynamicStatus_Type(Integer32):
    """Custom type vlanTrunkPortDynamicStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("trunking", 1),
          ("notTrunking", 2))
    )


_VlanTrunkPortDynamicStatus_Type.__name__ = "Integer32"
_VlanTrunkPortDynamicStatus_Object = MibTableColumn
vlanTrunkPortDynamicStatus = _VlanTrunkPortDynamicStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 14),
    _VlanTrunkPortDynamicStatus_Type()
)
vlanTrunkPortDynamicStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicStatus.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicStatus.setDescription("Indicates whether the specified interface is either acting as a trunk or not. This is a result of the vlanTrunkPortDynamicState and the ifOperStatus of the trunk port itself.")
_VlanTrunkPortVtpEnabled_Type = TruthValue
_VlanTrunkPortVtpEnabled_Object = MibTableColumn
vlanTrunkPortVtpEnabled = _VlanTrunkPortVtpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 15),
    _VlanTrunkPortVtpEnabled_Type()
)
vlanTrunkPortVtpEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVtpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVtpEnabled.setDescription("Some trunk interface modules allow VTP to be enabled/disabled seperately from that of the central device. In such a case this object provides management a way to remotely enable VTP on that module. If a module does not support a seperate VTP enabled state then this object shall always return 'true' and will accept no other value during a SET operation.")


class _VlanTrunkPortEncapsulationOperType_Type(Integer32):
    """Custom type vlanTrunkPortEncapsulationOperType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("isl", 1),
          ("dot10", 2),
          ("lane", 3),
          ("dot1Q", 4),
          ("negotiating", 5),
          ("notApplicable", 6))
    )


_VlanTrunkPortEncapsulationOperType_Type.__name__ = "Integer32"
_VlanTrunkPortEncapsulationOperType_Object = MibTableColumn
vlanTrunkPortEncapsulationOperType = _VlanTrunkPortEncapsulationOperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 16),
    _VlanTrunkPortEncapsulationOperType_Type()
)
vlanTrunkPortEncapsulationOperType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortEncapsulationOperType.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortEncapsulationOperType.setDescription("The type of VLAN encapsulation in use on this trunk port. For intefaces with vlanTrunkPortDynamicStatus of notTrunking(2) the vlanTrunkPortEncapsulationOperType shall be notApplicable(6).")


class _VlanTrunkPortVlansEnabled2k_Type(OctetString):
    """Custom type vlanTrunkPortVlansEnabled2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansEnabled2k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansEnabled2k_Object = MibTableColumn
vlanTrunkPortVlansEnabled2k = _VlanTrunkPortVlansEnabled2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 17),
    _VlanTrunkPortVlansEnabled2k_Type()
)
vlanTrunkPortVlansEnabled2k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled2k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is enabled for sending and receiving frames on that VLAN; if the bit is set to '0', then the system is disabled from sending and receiving frames on that VLAN. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VlanTrunkPortVlansEnabled3k_Type(OctetString):
    """Custom type vlanTrunkPortVlansEnabled3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansEnabled3k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansEnabled3k_Object = MibTableColumn
vlanTrunkPortVlansEnabled3k = _VlanTrunkPortVlansEnabled3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 18),
    _VlanTrunkPortVlansEnabled3k_Type()
)
vlanTrunkPortVlansEnabled3k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled3k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is enabled for sending and receiving frames on that VLAN; if the bit is set to '0', then the system is disabled from sending and receiving frames on that VLAN. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VlanTrunkPortVlansEnabled4k_Type(OctetString):
    """Custom type vlanTrunkPortVlansEnabled4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansEnabled4k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansEnabled4k_Object = MibTableColumn
vlanTrunkPortVlansEnabled4k = _VlanTrunkPortVlansEnabled4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 19),
    _VlanTrunkPortVlansEnabled4k_Type()
)
vlanTrunkPortVlansEnabled4k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled4k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansEnabled4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is enabled for sending and receiving frames on that VLAN; if the bit is set to '0', then the system is disabled from sending and receiving frames on that VLAN. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VtpVlansPruningEligible2k_Type(OctetString):
    """Custom type vtpVlansPruningEligible2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VtpVlansPruningEligible2k_Type.__name__ = "OctetString"
_VtpVlansPruningEligible2k_Object = MibTableColumn
vtpVlansPruningEligible2k = _VtpVlansPruningEligible2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 20),
    _VtpVlansPruningEligible2k_Type()
)
vtpVlansPruningEligible2k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible2k.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is permitted to prune that VLAN on this trunk port; if the bit is set to '0', then the system must not prune that VLAN on this trunk port. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VtpVlansPruningEligible3k_Type(OctetString):
    """Custom type vtpVlansPruningEligible3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VtpVlansPruningEligible3k_Type.__name__ = "OctetString"
_VtpVlansPruningEligible3k_Object = MibTableColumn
vtpVlansPruningEligible3k = _VtpVlansPruningEligible3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 21),
    _VtpVlansPruningEligible3k_Type()
)
vtpVlansPruningEligible3k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible3k.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is permitted to prune that VLAN on this trunk port; if the bit is set to '0', then the system must not prune that VLAN on this trunk port. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VtpVlansPruningEligible4k_Type(OctetString):
    """Custom type vtpVlansPruningEligible4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VtpVlansPruningEligible4k_Type.__name__ = "OctetString"
_VtpVlansPruningEligible4k_Object = MibTableColumn
vtpVlansPruningEligible4k = _VtpVlansPruningEligible4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 22),
    _VtpVlansPruningEligible4k_Type()
)
vtpVlansPruningEligible4k.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible4k.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlansPruningEligible4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local system is permitted to prune that VLAN on this trunk port; if the bit is set to '0', then the system must not prune that VLAN on this trunk port. The default value is zero length string. To avoid conflicts between overlapping partial updates by multiple managers, i.e., updates which modify only a portion of an instance of this object (e.g., enable/disable a single VLAN on the trunk port), any SNMP Set operation accessing an instance of this object should also write the value of vlanTrunkPortSetSerialNo.")


class _VlanTrunkPortVlansXmitJoined2k_Type(OctetString):
    """Custom type vlanTrunkPortVlansXmitJoined2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansXmitJoined2k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansXmitJoined2k_Object = MibTableColumn
vlanTrunkPortVlansXmitJoined2k = _VlanTrunkPortVlansXmitJoined2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 23),
    _VlanTrunkPortVlansXmitJoined2k_Type()
)
vlanTrunkPortVlansXmitJoined2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined2k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then this VLAN is presently being forwarded on this trunk port, i.e., it is not pruned; if the bit is set to '0', then this VLAN is presently not being forwarded on this trunk port, either because it is pruned or for some other reason.")


class _VlanTrunkPortVlansXmitJoined3k_Type(OctetString):
    """Custom type vlanTrunkPortVlansXmitJoined3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansXmitJoined3k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansXmitJoined3k_Object = MibTableColumn
vlanTrunkPortVlansXmitJoined3k = _VlanTrunkPortVlansXmitJoined3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 24),
    _VlanTrunkPortVlansXmitJoined3k_Type()
)
vlanTrunkPortVlansXmitJoined3k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined3k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then this VLAN is presently being forwarded on this trunk port, i.e., it is not pruned; if the bit is set to '0', then this VLAN is presently not being forwarded on this trunk port, either because it is pruned or for some other reason.")


class _VlanTrunkPortVlansXmitJoined4k_Type(OctetString):
    """Custom type vlanTrunkPortVlansXmitJoined4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansXmitJoined4k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansXmitJoined4k_Object = MibTableColumn
vlanTrunkPortVlansXmitJoined4k = _VlanTrunkPortVlansXmitJoined4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 25),
    _VlanTrunkPortVlansXmitJoined4k_Type()
)
vlanTrunkPortVlansXmitJoined4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined4k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansXmitJoined4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then this VLAN is presently being forwarded on this trunk port, i.e., it is not pruned; if the bit is set to '0', then this VLAN is presently not being forwarded on this trunk port, either because it is pruned or for some other reason.")


class _VlanTrunkPortVlansRcvJoined2k_Type(OctetString):
    """Custom type vlanTrunkPortVlansRcvJoined2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansRcvJoined2k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansRcvJoined2k_Object = MibTableColumn
vlanTrunkPortVlansRcvJoined2k = _VlanTrunkPortVlansRcvJoined2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 26),
    _VlanTrunkPortVlansRcvJoined2k_Type()
)
vlanTrunkPortVlansRcvJoined2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined2k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined2k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 1024 through 2047 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 1024 through 1031; the second octet to VLANs 1032 through 1039; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local switch is currently sending joins for this VLAN on this trunk port, i.e., it is asking to receive frames for this VLAN; if the bit is set to '0', then the local switch is not currently sending joins for this VLAN on this trunk port.")


class _VlanTrunkPortVlansRcvJoined3k_Type(OctetString):
    """Custom type vlanTrunkPortVlansRcvJoined3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansRcvJoined3k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansRcvJoined3k_Object = MibTableColumn
vlanTrunkPortVlansRcvJoined3k = _VlanTrunkPortVlansRcvJoined3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 27),
    _VlanTrunkPortVlansRcvJoined3k_Type()
)
vlanTrunkPortVlansRcvJoined3k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined3k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined3k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 2048 through 3071 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local switch is currently sending joins for this VLAN on this trunk port, i.e., it is asking to receive frames for this VLAN; if the bit is set to '0', then the local switch is not currently sending joins for this VLAN on this trunk port.")


class _VlanTrunkPortVlansRcvJoined4k_Type(OctetString):
    """Custom type vlanTrunkPortVlansRcvJoined4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VlanTrunkPortVlansRcvJoined4k_Type.__name__ = "OctetString"
_VlanTrunkPortVlansRcvJoined4k_Object = MibTableColumn
vlanTrunkPortVlansRcvJoined4k = _VlanTrunkPortVlansRcvJoined4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 28),
    _VlanTrunkPortVlansRcvJoined4k_Type()
)
vlanTrunkPortVlansRcvJoined4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined4k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansRcvJoined4k.setDescription("A string of octets containing one bit per VLAN for VLANS with VlanIndex values of 3072 through 4095 in the management domain on this trunk port. The first octet corresponds to VLANs with VlanIndex values of 3072 through 3079; the second octet to VLANs 3080 through 3087; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. If the bit corresponding to a VLAN is set to '1', then the local switch is currently sending joins for this VLAN on this trunk port, i.e., it is asking to receive frames for this VLAN; if the bit is set to '0', then the local switch is not currently sending joins for this VLAN on this trunk port.")


class _VlanTrunkPortDot1qTunnel_Type(Integer32):
    """Custom type vlanTrunkPortDot1qTunnel based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("trunk", 1),
          ("access", 2),
          ("disabled", 3))
    )


_VlanTrunkPortDot1qTunnel_Type.__name__ = "Integer32"
_VlanTrunkPortDot1qTunnel_Object = MibTableColumn
vlanTrunkPortDot1qTunnel = _VlanTrunkPortDot1qTunnel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 29),
    _VlanTrunkPortDot1qTunnel_Type()
)
vlanTrunkPortDot1qTunnel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vlanTrunkPortDot1qTunnel.setStatus("deprecated")
if mibBuilder.loadTexts:
    vlanTrunkPortDot1qTunnel.setDescription("Indicates dot1qtunnel mode of the port. If the portDot1qTunnel is set to 'trunk' mode, the port's vlanTrunkPortDynamicState will be changed to 'onNoNegotiate' and the vlanTrunkPortEncapsulationType will be set to 'dot1Q'. These values cannot be changed unless dot1q tunnel is disabled on this port. If the portDot1qTunnel mode is set to 'access' mode, the port's vlanTrunkPortDynamicState will be set to 'off'.And the value of vlanTrunkPortDynamicState cannot be changed unless dot1q tunnel is disabled on this port. 1Q packets received on this access port will remain. Setting the port to dot1q tunnel 'disabled' mode causes the dot1q tunnel feature to be disabled on this port. This object can't be set to 'trunk' or 'access' mode, when vlanTrunkPortsDot1qTag object is set to 'false'. This object has been deprecated and is replaced by the object 'cltcDot1qTunnelMode' in the CISCO-L2-TUNNEL-CONFIG-MIB")
_VlanTrunkPortVlansActiveFirst2k_Type = Cisco2KVlanList
_VlanTrunkPortVlansActiveFirst2k_Object = MibTableColumn
vlanTrunkPortVlansActiveFirst2k = _VlanTrunkPortVlansActiveFirst2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 30),
    _VlanTrunkPortVlansActiveFirst2k_Type()
)
vlanTrunkPortVlansActiveFirst2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansActiveFirst2k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansActiveFirst2k.setDescription("A string of octets containing one bit per VLAN with VlanIndex values of 0 through 2047. If the bit corresponding to a VLAN is set to 1, it indicates that vlan is allowed and active in management domain. If the bit corresponding to a VLAN is set to 0, it indicates that vlan is not allowed or not active in management domain.")
_VlanTrunkPortVlansActiveSecond2k_Type = Cisco2KVlanList
_VlanTrunkPortVlansActiveSecond2k_Object = MibTableColumn
vlanTrunkPortVlansActiveSecond2k = _VlanTrunkPortVlansActiveSecond2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 1, 1, 31),
    _VlanTrunkPortVlansActiveSecond2k_Type()
)
vlanTrunkPortVlansActiveSecond2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansActiveSecond2k.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortVlansActiveSecond2k.setDescription("A string of octets containing one bit per VLAN with VlanIndex values of 2048 through 4095. If the bit corresponding to a VLAN is set to 1, it indicates that vlan is allowed and active in management domain. If the bit corresponding to a VLAN is set to 0, it indicates that vlan is not allowed or not active in management domain.")
_VlanTrunkPortSetSerialNo_Type = TestAndIncr
_VlanTrunkPortSetSerialNo_Object = MibScalar
vlanTrunkPortSetSerialNo = _VlanTrunkPortSetSerialNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 2),
    _VlanTrunkPortSetSerialNo_Type()
)
vlanTrunkPortSetSerialNo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vlanTrunkPortSetSerialNo.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortSetSerialNo.setDescription("An advisory lock used to allow several cooperating SNMPv2 managers to coordinate their use of the SNMPv2 set operation acting upon any instance of vlanTrunkPortVlansEnabled.")


class _VlanTrunkPortsDot1qTag_Type(TruthValue):
    """Custom type vlanTrunkPortsDot1qTag based on TruthValue"""
    defaultValue = 2


_VlanTrunkPortsDot1qTag_Type.__name__ = "TruthValue"
_VlanTrunkPortsDot1qTag_Object = MibScalar
vlanTrunkPortsDot1qTag = _VlanTrunkPortsDot1qTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 6, 3),
    _VlanTrunkPortsDot1qTag_Type()
)
vlanTrunkPortsDot1qTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vlanTrunkPortsDot1qTag.setStatus("deprecated")
if mibBuilder.loadTexts:
    vlanTrunkPortsDot1qTag.setDescription("An indication of whether the tagging on all VLANs including native VLAN for all 802.1q trunks is enabled. If this object has a value of true(1) then all VLANs including native VLAN are tagged. If the value is false(2) then all VLANs excluding native VLAN are tagged. This object has been deprecated and is replaced by the object 'cltcDot1qAllTaggedEnabled' in the CISCO-L2-TUNNEL-CONFIG-MIB")
_VtpDiscover_ObjectIdentity = ObjectIdentity
vtpDiscover = _VtpDiscover_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7)
)
_VtpDiscoverTable_Object = MibTable
vtpDiscoverTable = _VtpDiscoverTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 1)
)
if mibBuilder.loadTexts:
    vtpDiscoverTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverTable.setDescription("This table contains information related to the discovery of the VTP members in the designated management domain. This table is not instantiated when managementDomainVersionInUse is version1(1), version2(3) or none(3).")
_VtpDiscoverEntry_Object = MibTableRow
vtpDiscoverEntry = _VtpDiscoverEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 1, 1)
)
vtpDiscoverEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
)
if mibBuilder.loadTexts:
    vtpDiscoverEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverEntry.setDescription("Information related to the discovery of the VTP members in one management domain.")


class _VtpDiscoverAction_Type(Integer32):
    """Custom type vtpDiscoverAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("discover", 1),
          ("noOperation", 2),
          ("purgeResult", 3))
    )


_VtpDiscoverAction_Type.__name__ = "Integer32"
_VtpDiscoverAction_Object = MibTableColumn
vtpDiscoverAction = _VtpDiscoverAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 1, 1, 1),
    _VtpDiscoverAction_Type()
)
vtpDiscoverAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpDiscoverAction.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverAction.setDescription("When this object is set to discover(1), all the entries in vtpDiscoverResultTable for the corresponding management domain will be removed and the local device will begin to discover all VTP members in the management domain. Upon the successful completion of discovery, the discovered result will be stored in the vtpDiscoverResultTable. If vtpDiscoverStatus is inProgress(1), setting vtpDiscoverAction to discover(1) will fail. When this object is set to purgeResult(3), all the entries of vtpDiscoverResultTable for the corresponding management domain will be removed from vtpDiscoverResultTable. When this object is set to noOperation(2), no action will be taken. When read, this object always returns noOperation(2).")


class _VtpDiscoverStatus_Type(Integer32):
    """Custom type vtpDiscoverStatus based on Integer32"""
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
        *(("inProgress", 1),
          ("succeeded", 2),
          ("resourceUnavailable", 3),
          ("someOtherError", 4))
    )


_VtpDiscoverStatus_Type.__name__ = "Integer32"
_VtpDiscoverStatus_Object = MibTableColumn
vtpDiscoverStatus = _VtpDiscoverStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 1, 1, 2),
    _VtpDiscoverStatus_Type()
)
vtpDiscoverStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverStatus.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverStatus.setDescription("The current status of VTP discovery. inProgress - a discovery is in progress; succeeded - the discovery was completed successfully (this value is also used when no discover has been invoked since the last time the local system restarted); resourceUnavailable - the discovery failed because the required allocation of a resource is presently unavailable. someOtherError - 'the discovery failed due to a reason no listed.")
_VtpLastDiscoverTime_Type = TimeStamp
_VtpLastDiscoverTime_Object = MibTableColumn
vtpLastDiscoverTime = _VtpLastDiscoverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 1, 1, 3),
    _VtpLastDiscoverTime_Type()
)
vtpLastDiscoverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpLastDiscoverTime.setStatus("current")
if mibBuilder.loadTexts:
    vtpLastDiscoverTime.setDescription("The value of sysUpTime at which the last discovery was completed. A value of zero indicates that no discovery has been invoked since last time the local system restarted.")
_VtpDiscoverResultTable_Object = MibTable
vtpDiscoverResultTable = _VtpDiscoverResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2)
)
if mibBuilder.loadTexts:
    vtpDiscoverResultTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultTable.setDescription("The table containing information of discovered VTP members in the management domain in which the local system is participating. This table is not instantiated when managementDomainVersionInUse is version1(1), version2(2) or none(3).")
_VtpDiscoverResultEntry_Object = MibTableRow
vtpDiscoverResultEntry = _VtpDiscoverResultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1)
)
vtpDiscoverResultEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpDiscoverResultIndex"),
)
if mibBuilder.loadTexts:
    vtpDiscoverResultEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultEntry.setDescription("A conceptual row is created for each VTP member which is found through successful discovery.")
_VtpDiscoverResultIndex_Type = Unsigned32
_VtpDiscoverResultIndex_Object = MibTableColumn
vtpDiscoverResultIndex = _VtpDiscoverResultIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 1),
    _VtpDiscoverResultIndex_Type()
)
vtpDiscoverResultIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultIndex.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultIndex.setDescription("A value assigned by the system which identifies a VTP member and the associated database in the management domain.")


class _VtpDiscoverResultDatabaseName_Type(SnmpAdminString):
    """Custom type vtpDiscoverResultDatabaseName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDiscoverResultDatabaseName_Type.__name__ = "SnmpAdminString"
_VtpDiscoverResultDatabaseName_Object = MibTableColumn
vtpDiscoverResultDatabaseName = _VtpDiscoverResultDatabaseName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 2),
    _VtpDiscoverResultDatabaseName_Type()
)
vtpDiscoverResultDatabaseName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultDatabaseName.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultDatabaseName.setDescription("The database name associated with the discovered VTP member.")
_VtpDiscoverResultConflicting_Type = TruthValue
_VtpDiscoverResultConflicting_Object = MibTableColumn
vtpDiscoverResultConflicting = _VtpDiscoverResultConflicting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 3),
    _VtpDiscoverResultConflicting_Type()
)
vtpDiscoverResultConflicting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultConflicting.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultConflicting.setDescription("Indicates whether this VTP member contains conflicting information. true(1) indicates that this member has conflicting information of the database type in the management domain. false(2) indicates that there is no conflicting information of the database type in the management domain.")


class _VtpDiscoverResultDeviceId_Type(SnmpAdminString):
    """Custom type vtpDiscoverResultDeviceId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDiscoverResultDeviceId_Type.__name__ = "SnmpAdminString"
_VtpDiscoverResultDeviceId_Object = MibTableColumn
vtpDiscoverResultDeviceId = _VtpDiscoverResultDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 4),
    _VtpDiscoverResultDeviceId_Type()
)
vtpDiscoverResultDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultDeviceId.setDescription("The unique identifier of the device for this VTP member.")


class _VtpDiscoverResultPrimaryServer_Type(SnmpAdminString):
    """Custom type vtpDiscoverResultPrimaryServer based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDiscoverResultPrimaryServer_Type.__name__ = "SnmpAdminString"
_VtpDiscoverResultPrimaryServer_Object = MibTableColumn
vtpDiscoverResultPrimaryServer = _VtpDiscoverResultPrimaryServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 5),
    _VtpDiscoverResultPrimaryServer_Type()
)
vtpDiscoverResultPrimaryServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultPrimaryServer.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultPrimaryServer.setDescription("The unique identifier of the primary server for this VTP member and the associated database type. There are two different VTP servers, the primary server and the secondary server. When a local device is configured as a server for a certain database type, it becomes secondary server by default. Primary server is an operational role under which a server can initiate or change the VTP configuration of the database type. If this VTP member itself is the primary server, the value of this object is the same as the value of vtpDiscoverResultDeviceId of the instance.")
_VtpDiscoverResultRevNumber_Type = Gauge32
_VtpDiscoverResultRevNumber_Object = MibTableColumn
vtpDiscoverResultRevNumber = _VtpDiscoverResultRevNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 6),
    _VtpDiscoverResultRevNumber_Type()
)
vtpDiscoverResultRevNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultRevNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultRevNumber.setDescription("The current configuration revision number as known by the VTP member. When the database type is unknown for the VTP member, this value is 0.")


class _VtpDiscoverResultSystemName_Type(SnmpAdminString):
    """Custom type vtpDiscoverResultSystemName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDiscoverResultSystemName_Type.__name__ = "SnmpAdminString"
_VtpDiscoverResultSystemName_Object = MibTableColumn
vtpDiscoverResultSystemName = _VtpDiscoverResultSystemName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 7, 2, 1, 7),
    _VtpDiscoverResultSystemName_Type()
)
vtpDiscoverResultSystemName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDiscoverResultSystemName.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverResultSystemName.setDescription("sysName of the VTP member.")
_VtpDatabase_ObjectIdentity = ObjectIdentity
vtpDatabase = _VtpDatabase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8)
)
_VtpDatabaseTable_Object = MibTable
vtpDatabaseTable = _VtpDatabaseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1)
)
if mibBuilder.loadTexts:
    vtpDatabaseTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseTable.setDescription("This table contains information of the VTP databases. It is not instantiated when managementDomainVersionInUse is version1(1), version2(3) or none(3).")
_VtpDatabaseEntry_Object = MibTableRow
vtpDatabaseEntry = _VtpDatabaseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1)
)
vtpDatabaseEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpDatabaseIndex"),
)
if mibBuilder.loadTexts:
    vtpDatabaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseEntry.setDescription("Information about the status of the VTP database in the domain. Each VTP database type known to the local device type has an entry in this table. An entry is also created for unknown database which is notified through VTP advertisements from other VTP servers.")
_VtpDatabaseIndex_Type = Unsigned32
_VtpDatabaseIndex_Object = MibTableColumn
vtpDatabaseIndex = _VtpDatabaseIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 1),
    _VtpDatabaseIndex_Type()
)
vtpDatabaseIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vtpDatabaseIndex.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseIndex.setDescription("A value assigned by the system which uniquely identifies a VTP database in the local system.")


class _VtpDatabaseName_Type(SnmpAdminString):
    """Custom type vtpDatabaseName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDatabaseName_Type.__name__ = "SnmpAdminString"
_VtpDatabaseName_Object = MibTableColumn
vtpDatabaseName = _VtpDatabaseName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 2),
    _VtpDatabaseName_Type()
)
vtpDatabaseName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDatabaseName.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseName.setDescription("The name of the database.")


class _VtpDatabaseLocalMode_Type(Integer32):
    """Custom type vtpDatabaseLocalMode based on Integer32"""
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
        *(("client", 1),
          ("server", 2),
          ("transparent", 3),
          ("off", 4))
    )


_VtpDatabaseLocalMode_Type.__name__ = "Integer32"
_VtpDatabaseLocalMode_Object = MibTableColumn
vtpDatabaseLocalMode = _VtpDatabaseLocalMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 3),
    _VtpDatabaseLocalMode_Type()
)
vtpDatabaseLocalMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpDatabaseLocalMode.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseLocalMode.setDescription("The local VTP mode for a particular database type in this administrative domain. - 'client' indicates that the local system is acting as a VTP client of the database type. - 'server' indicates that the local system is acting as a VTP server of the database type. - 'transparent' indicates that the local system does not generate or listen to VTP messages of this database type, but forwards messages. This mode can also be set by the device itself when the size of database is too large for it to hold in DRAM. - 'off' indicates that the local system does not generate, listen to or forward any VTP messages of this database type. The default mode is 'client' for the database type known to the local device and 'transparent' for the unknown database type.")
_VtpDatabaseRevNumber_Type = Gauge32
_VtpDatabaseRevNumber_Object = MibTableColumn
vtpDatabaseRevNumber = _VtpDatabaseRevNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 4),
    _VtpDatabaseRevNumber_Type()
)
vtpDatabaseRevNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDatabaseRevNumber.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseRevNumber.setDescription("The current configuration revision number as known by the local device for this VTP 3 database type in the management domain. This value is updated (if necessary) whenever a VTP advertisement for the database type is received or generated. When the database type is unknown to the local device or no VTP advertisement for the database type is received or generated, its value is 0.")
_VtpDatabasePrimaryServer_Type = TruthValue
_VtpDatabasePrimaryServer_Object = MibTableColumn
vtpDatabasePrimaryServer = _VtpDatabasePrimaryServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 5),
    _VtpDatabasePrimaryServer_Type()
)
vtpDatabasePrimaryServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDatabasePrimaryServer.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabasePrimaryServer.setDescription("There are two kinds of VTP version 3 servers for a certain database type - the primary server and the secondary server. When a local device is configured as a server for a certain database type, it becomes secondary server by default. Primary server is an operational role under which a server can initiate or change the VTP configuration of the database type. A true(1) value indicates that the local device is the primary server of the database type in the management domain. A false(2) value indicates that the local device is not the primary server, or the database type is unknown to the local device.")


class _VtpDatabasePrimaryServerId_Type(SnmpAdminString):
    """Custom type vtpDatabasePrimaryServerId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDatabasePrimaryServerId_Type.__name__ = "SnmpAdminString"
_VtpDatabasePrimaryServerId_Object = MibTableColumn
vtpDatabasePrimaryServerId = _VtpDatabasePrimaryServerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 6),
    _VtpDatabasePrimaryServerId_Type()
)
vtpDatabasePrimaryServerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vtpDatabasePrimaryServerId.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabasePrimaryServerId.setDescription("The unique identifier of the primary server in the management domain for the database type. If no primary server is discovered for the database type, the object has a value of zero length string.")
_VtpDatabaseTakeOverPrimary_Type = TruthValue
_VtpDatabaseTakeOverPrimary_Object = MibTableColumn
vtpDatabaseTakeOverPrimary = _VtpDatabaseTakeOverPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 7),
    _VtpDatabaseTakeOverPrimary_Type()
)
vtpDatabaseTakeOverPrimary.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpDatabaseTakeOverPrimary.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseTakeOverPrimary.setDescription("There are two kinds of VTP version 3 servers for a certain database type - the primary server and the secondary server. When a local device is configured as a server for a certain database type, it becomes secondary server by default. Primary server is an operational role under which a server can initiate or change the VTP configuration of the database type. Setting this object to a true(1) value will advertise the configuration of this database type to the whole domain. In order to successfully setting this object to true(1), the value of vtpDatabaseLocalMode must be server(2). Besides that, when the VTP password is hidden from the configuration file, the password (vtpDatabaseTakeOverPassword) which matches the secret key (vtpAuthSecretKey) must be provided in the same data packet. When read, the object always returns false(2).")


class _VtpDatabaseTakeOverPassword_Type(SnmpAdminString):
    """Custom type vtpDatabaseTakeOverPassword based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpDatabaseTakeOverPassword_Type.__name__ = "SnmpAdminString"
_VtpDatabaseTakeOverPassword_Object = MibTableColumn
vtpDatabaseTakeOverPassword = _VtpDatabaseTakeOverPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 8, 1, 1, 8),
    _VtpDatabaseTakeOverPassword_Type()
)
vtpDatabaseTakeOverPassword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpDatabaseTakeOverPassword.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseTakeOverPassword.setDescription("When read, this object always returns the value of a zero-length octet string. In the case that the VTP password is hidden from the configuration and the local device intends to take over the whole domain, this object must be set to the matching password with the secret key (vtpAuthSecretKey) in the same data packet as which the vtpDatabaseTakeOverPrimary is in. In all the other situations, setting a valid value to this object has no impact on the system.")
_VtpAuthentication_ObjectIdentity = ObjectIdentity
vtpAuthentication = _VtpAuthentication_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9)
)
_VtpAuthenticationTable_Object = MibTable
vtpAuthenticationTable = _VtpAuthenticationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9, 1)
)
if mibBuilder.loadTexts:
    vtpAuthenticationTable.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthenticationTable.setDescription("The table contains the authentication information of VTP in which the local system participates. The security mechanism of VTP relies on a secret key that is used to alter the MD5 digest of the packets transmitted on the wire. The secret value is created from a password that may be saved in plain text in the configuration or hidden from the configuration. The device creating or modifying the VTP configuration signs it using the MD5 digest generated from the secret key before advertising it. Other devices in the domain receive this configuration use the same secret key to accept it if correctly signed or drop it otherwise. The user has the option to hide the password from the configuration. Once the password is hidden, the secret key generated from the password is shown in the configuration instead, and there is no other way to show the password in plain text again but clearing it or resetting it. In an un-trusted area, the password on a device can be configured without being unveiled. After that, it has to be provided again by setting the same value to vtpDatabaseTakeOverPassword if the user wants to take over the whole VTP management domain of the database type. When managementDomainVersionInUse is version3(4), the authentication mechanism is common to all VTP database type.")
_VtpAuthEntry_Object = MibTableRow
vtpAuthEntry = _VtpAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9, 1, 1)
)
vtpAuthEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
)
if mibBuilder.loadTexts:
    vtpAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthEntry.setDescription("Information about the status of the VTP authentication information in one domain.")


class _VtpAuthPassword_Type(SnmpAdminString):
    """Custom type vtpAuthPassword based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VtpAuthPassword_Type.__name__ = "SnmpAdminString"
_VtpAuthPassword_Object = MibTableColumn
vtpAuthPassword = _VtpAuthPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9, 1, 1, 1),
    _VtpAuthPassword_Type()
)
vtpAuthPassword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpAuthPassword.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthPassword.setDescription("By default, this object has a value of a zero-length character string and is considered to be not configured. The device uses the password to generate the secret key. It can be stored in the configuration in plain text or hidden from the configuration. If a VTP server intends to modify the database's configuration in the domain but the password was hidden from the configuration, the same password (vtpDatabaseTakeOverPassword) as the hidden one has to be provided. When this object is set alone, vtpAuthPasswordType is set to plaintext(1) automatically by the system. Setting this object to a zero length character string resets the password to its default value and the password is considered as not configured. This object is not allowed to be set at the same time when vtpAuthSecretKey is set. When the vtpAuthPasswordType is hidden(2), this object will return a zero-length character string when read.")


class _VtpAuthPasswordType_Type(Integer32):
    """Custom type vtpAuthPasswordType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("plaintext", 1),
          ("hidden", 2))
    )


_VtpAuthPasswordType_Type.__name__ = "Integer32"
_VtpAuthPasswordType_Object = MibTableColumn
vtpAuthPasswordType = _VtpAuthPasswordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9, 1, 1, 2),
    _VtpAuthPasswordType_Type()
)
vtpAuthPasswordType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpAuthPasswordType.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthPasswordType.setDescription("By default this object has the value as plaintext(1) and the VTP password is stored in the configuration file in plain text. Setting this object to hidden(2) will hide the password from the configuration. Once this object is set to hidden(2), it cannot be set to plaintext(1) alone. However, it may be set to plaintext(1) at the same time the password is set.")


class _VtpAuthSecretKey_Type(OctetString):
    """Custom type vtpAuthSecretKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
    )


_VtpAuthSecretKey_Type.__name__ = "OctetString"
_VtpAuthSecretKey_Object = MibTableColumn
vtpAuthSecretKey = _VtpAuthSecretKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 9, 1, 1, 3),
    _VtpAuthSecretKey_Type()
)
vtpAuthSecretKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vtpAuthSecretKey.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthSecretKey.setDescription("The device creating or modifying the VTP configuration signs it using the MD5 digest generated from the secret key before advertising it. Other devices in the domain receiving this configuration use the same secret key to accept it if it was correctly signed or drop it otherwise. By default, the object has the value as a zero-length string and this value is read only. It is set to this value automatically when the password (vtpAuthPassword) is set to a zero-length octet string. The secret key can be either generated using the password or configured by the user. Once the secret key is configured by the user, it is stored as a hexadecimal string in the device's configuration and the password is considered to be the secret key's matching password and hidden from the configuration automatically. This object is not allowed to be set at the same time when vtpAuthPassword is set. The secret key is overwritten by a newly generated secret key when the password is re-configured.")
_VlanStatistics_ObjectIdentity = ObjectIdentity
vlanStatistics = _VlanStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 10)
)
_VlanStatsVlans_Type = Unsigned32
_VlanStatsVlans_Object = MibScalar
vlanStatsVlans = _VlanStatsVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 10, 1),
    _VlanStatsVlans_Type()
)
vlanStatsVlans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanStatsVlans.setStatus("current")
if mibBuilder.loadTexts:
    vlanStatsVlans.setDescription("This object indicates the number of the existing manageable VLANs with VLAN indices from 1 to 1024 in the system.")
_VlanStatsExtendedVlans_Type = Unsigned32
_VlanStatsExtendedVlans_Object = MibScalar
vlanStatsExtendedVlans = _VlanStatsExtendedVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 10, 2),
    _VlanStatsExtendedVlans_Type()
)
vlanStatsExtendedVlans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanStatsExtendedVlans.setStatus("current")
if mibBuilder.loadTexts:
    vlanStatsExtendedVlans.setDescription("This object indicates the number of the existing manageable VLANs with VLAN indices greater than 1024 in the system.")
_VlanStatsInternalVlans_Type = Unsigned32
_VlanStatsInternalVlans_Object = MibScalar
vlanStatsInternalVlans = _VlanStatsInternalVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 10, 3),
    _VlanStatsInternalVlans_Type()
)
vlanStatsInternalVlans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanStatsInternalVlans.setStatus("current")
if mibBuilder.loadTexts:
    vlanStatsInternalVlans.setDescription("This object indicates the number of the internal VLANs existing in the system.")
_VlanStatsFreeVlans_Type = Unsigned32
_VlanStatsFreeVlans_Object = MibScalar
vlanStatsFreeVlans = _VlanStatsFreeVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 1, 10, 4),
    _VlanStatsFreeVlans_Type()
)
vlanStatsFreeVlans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vlanStatsFreeVlans.setStatus("current")
if mibBuilder.loadTexts:
    vlanStatsFreeVlans.setDescription("This object indicates the number of the free or unused VLANs in the system.")
_VtpNotifications_ObjectIdentity = ObjectIdentity
vtpNotifications = _VtpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2)
)
_VtpNotificationsPrefix_ObjectIdentity = ObjectIdentity
vtpNotificationsPrefix = _VtpNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0)
)
_VtpNotificationsObjects_ObjectIdentity = ObjectIdentity
vtpNotificationsObjects = _VtpNotificationsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 1)
)


class _VtpVlanPortLocalSegment_Type(Integer32):
    """Custom type vtpVlanPortLocalSegment based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VtpVlanPortLocalSegment_Type.__name__ = "Integer32"
_VtpVlanPortLocalSegment_Object = MibScalar
vtpVlanPortLocalSegment = _VtpVlanPortLocalSegment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 1, 1),
    _VtpVlanPortLocalSegment_Type()
)
vtpVlanPortLocalSegment.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    vtpVlanPortLocalSegment.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanPortLocalSegment.setDescription("The ring (segment) number in use on a 802.5 ring. For bridges supporting RFC 1525, this value is the same as given by dot1dSrPortLocalSegment for the bridge port attached to that ring. When tokenRing VLANs are in use, each 'trNet' VLAN can/does have a different instance of dot1dSrPortLocalSegment for each physical port. Note that access to the particuler instance of dot1dSrPortLocalSegment requires knowledge of how the agent supports the multiple 'contexts' required to implement RFC 1525 for multiple VLANs; also note that the assignment of ifIndex values may be different in different 'contexts'.")
_VtpMIBConformance_ObjectIdentity = ObjectIdentity
vtpMIBConformance = _VtpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3)
)
_VtpMIBCompliances_ObjectIdentity = ObjectIdentity
vtpMIBCompliances = _VtpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1)
)
_VtpMIBGroups_ObjectIdentity = ObjectIdentity
vtpMIBGroups = _VtpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2)
)
managementDomainEntry.registerAugmentions(
    ("CISCO-VTP-MIB",
     "vtpEditControlEntry")
)
vtpEditControlEntry.setIndexNames(*managementDomainEntry.getIndexNames())
managementDomainEntry.registerAugmentions(
    ("CISCO-VTP-MIB",
     "vtpStatsEntry")
)
vtpStatsEntry.setIndexNames(*managementDomainEntry.getIndexNames())

# Managed Objects groups

vtpBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 1)
)
vtpBasicGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpVersion"),
        ("CISCO-VTP-MIB", "vtpMaxVlanStorage"),
        ("CISCO-VTP-MIB", "vtpNotificationsEnabled"),
        ("CISCO-VTP-MIB", "managementDomainName"),
        ("CISCO-VTP-MIB", "managementDomainLocalMode"),
        ("CISCO-VTP-MIB", "managementDomainConfigRevNumber"),
        ("CISCO-VTP-MIB", "managementDomainLastUpdater"),
        ("CISCO-VTP-MIB", "managementDomainLastChange"),
        ("CISCO-VTP-MIB", "managementDomainTftpServer"),
        ("CISCO-VTP-MIB", "managementDomainTftpPathname"),
        ("CISCO-VTP-MIB", "managementDomainRowStatus"))
)
if mibBuilder.loadTexts:
    vtpBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpBasicGroup.setDescription("A collection of objects providing basic status and control of a VTP implementation.")

vtpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 4)
)
vtpStatsGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpInSummaryAdverts"),
        ("CISCO-VTP-MIB", "vtpInSubsetAdverts"),
        ("CISCO-VTP-MIB", "vtpInAdvertRequests"),
        ("CISCO-VTP-MIB", "vtpOutSummaryAdverts"),
        ("CISCO-VTP-MIB", "vtpOutSubsetAdverts"),
        ("CISCO-VTP-MIB", "vtpOutAdvertRequests"),
        ("CISCO-VTP-MIB", "vtpConfigRevNumberErrors"),
        ("CISCO-VTP-MIB", "vtpConfigDigestErrors"))
)
if mibBuilder.loadTexts:
    vtpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpStatsGroup.setDescription("A collection of objects providing VTP statistics.")

vtpTrunkPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 5)
)
vtpTrunkPortGroup.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortManagementDomain"),
        ("CISCO-VTP-MIB", "vlanTrunkPortEncapsulationType"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled"),
        ("CISCO-VTP-MIB", "vlanTrunkPortNativeVlan"),
        ("CISCO-VTP-MIB", "vlanTrunkPortRowStatus"),
        ("CISCO-VTP-MIB", "vlanTrunkPortSetSerialNo"))
)
if mibBuilder.loadTexts:
    vtpTrunkPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPortGroup.setDescription("A collection of objects providing information on trunk ports.")

vtpTrunkPruningGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 7)
)
vtpTrunkPruningGroup.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortInJoins"),
        ("CISCO-VTP-MIB", "vlanTrunkPortOutJoins"),
        ("CISCO-VTP-MIB", "vlanTrunkPortOldAdverts"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansPruningEligible"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined"))
)
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup.setDescription("A collection of objects providing information on VLAN pruning.")

vtpTrunkPruningGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 10)
)
vtpTrunkPruningGroup2.setObjects(
    ("CISCO-VTP-MIB", "managementDomainPruningState")
)
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup2.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup2.setDescription("A collection of object providing information on whether VLAN pruning is enabled.")

vtpTrunkPortGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 11)
)
vtpTrunkPortGroup2.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortDynamicState"),
        ("CISCO-VTP-MIB", "vlanTrunkPortDynamicStatus"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVtpEnabled"))
)
if mibBuilder.loadTexts:
    vtpTrunkPortGroup2.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPortGroup2.setDescription("Additional functionality added to the vlanTrunkPortTable.")

vtpVersion2BasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 12)
)
vtpVersion2BasicGroup.setObjects(
    ("CISCO-VTP-MIB", "managementDomainVersionInUse")
)
if mibBuilder.loadTexts:
    vtpVersion2BasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVersion2BasicGroup.setDescription("The object required to indicate the version of VTP in use by a management domain.")

vtpVlanInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 13)
)
vtpVlanInfoGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanState"),
        ("CISCO-VTP-MIB", "vtpVlanType"),
        ("CISCO-VTP-MIB", "vtpVlanName"),
        ("CISCO-VTP-MIB", "vtpVlanMtu"),
        ("CISCO-VTP-MIB", "vtpVlanDot10Said"),
        ("CISCO-VTP-MIB", "vtpVlanRingNumber"),
        ("CISCO-VTP-MIB", "vtpVlanBridgeNumber"),
        ("CISCO-VTP-MIB", "vtpVlanStpType"),
        ("CISCO-VTP-MIB", "vtpVlanParentVlan"),
        ("CISCO-VTP-MIB", "vtpVlanTranslationalVlan1"),
        ("CISCO-VTP-MIB", "vtpVlanTranslationalVlan2"),
        ("CISCO-VTP-MIB", "vtpVlanBridgeType"),
        ("CISCO-VTP-MIB", "vtpVlanAreHopCount"),
        ("CISCO-VTP-MIB", "vtpVlanSteHopCount"),
        ("CISCO-VTP-MIB", "vtpVlanIsCRFBackup"))
)
if mibBuilder.loadTexts:
    vtpVlanInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanInfoGroup.setDescription("A collection of objects for monitoring VLAN information.")

vtpVlanInfoEditGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 14)
)
vtpVlanInfoEditGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanEditOperation"),
        ("CISCO-VTP-MIB", "vtpVlanApplyStatus"),
        ("CISCO-VTP-MIB", "vtpVlanEditBufferOwner"),
        ("CISCO-VTP-MIB", "vtpVlanEditConfigRevNumber"),
        ("CISCO-VTP-MIB", "vtpVlanEditState"),
        ("CISCO-VTP-MIB", "vtpVlanEditType"),
        ("CISCO-VTP-MIB", "vtpVlanEditName"),
        ("CISCO-VTP-MIB", "vtpVlanEditMtu"),
        ("CISCO-VTP-MIB", "vtpVlanEditDot10Said"),
        ("CISCO-VTP-MIB", "vtpVlanEditRingNumber"),
        ("CISCO-VTP-MIB", "vtpVlanEditBridgeNumber"),
        ("CISCO-VTP-MIB", "vtpVlanEditStpType"),
        ("CISCO-VTP-MIB", "vtpVlanEditParentVlan"),
        ("CISCO-VTP-MIB", "vtpVlanEditRowStatus"),
        ("CISCO-VTP-MIB", "vtpVlanEditTranslationalVlan1"),
        ("CISCO-VTP-MIB", "vtpVlanEditTranslationalVlan2"),
        ("CISCO-VTP-MIB", "vtpVlanEditBridgeType"),
        ("CISCO-VTP-MIB", "vtpVlanEditAreHopCount"),
        ("CISCO-VTP-MIB", "vtpVlanEditSteHopCount"),
        ("CISCO-VTP-MIB", "vtpVlanEditIsCRFBackup"))
)
if mibBuilder.loadTexts:
    vtpVlanInfoEditGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanInfoEditGroup.setDescription("A collection of objects for editing VLAN information in VTP Servers.")

vtpTrunkPortGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 15)
)
vtpTrunkPortGroup3.setObjects(
    ("CISCO-VTP-MIB", "vlanTrunkPortEncapsulationOperType")
)
if mibBuilder.loadTexts:
    vtpTrunkPortGroup3.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPortGroup3.setDescription("Additional functionality added to the vlanTrunkPortTable.")

vtp4kVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 16)
)
vtp4kVlanGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanTypeExt"),
        ("CISCO-VTP-MIB", "vtpVlanEditTypeExt"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled4k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible2k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible3k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible4k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined4k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined4k"))
)
if mibBuilder.loadTexts:
    vtp4kVlanGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    vtp4kVlanGroup.setDescription("A collection of objects providing information for VLANS with VlanIndex from 1024 to 4095. vtp4kVlanGroup object is superseded by vtp4kVlanGroupRev1.")

vtpDot1qTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 17)
)
vtpDot1qTunnelGroup.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortsDot1qTag"),
        ("CISCO-VTP-MIB", "vlanTrunkPortDot1qTunnel"))
)
if mibBuilder.loadTexts:
    vtpDot1qTunnelGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    vtpDot1qTunnelGroup.setDescription("A collection of objects providing information for dot1qtunnel feature. vtpDot1qTunnelGroup object is superseded by vtpDot1qTunnelGroup2.")

vtpVlanIfIndexGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 18)
)
vtpVlanIfIndexGroup.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanIfIndex")
)
if mibBuilder.loadTexts:
    vtpVlanIfIndexGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanIfIndexGroup.setDescription("A collection of objects providing information for mapping of VLAN ID to its corresponding ifIndex.")

vtpVlanInfoEditGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 19)
)
vtpVlanInfoEditGroup2.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanEditModifiedVlan")
)
if mibBuilder.loadTexts:
    vtpVlanInfoEditGroup2.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanInfoEditGroup2.setDescription("A collection of objects for editing VLAN information when only one VLAN is allowed to be edited for each 'apply' operation.")

vtp4kVlanGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 20)
)
vtp4kVlanGroupRev1.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanTypeExt"),
        ("CISCO-VTP-MIB", "vtpVlanEditTypeExt2"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansEnabled4k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible2k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible3k"),
        ("CISCO-VTP-MIB", "vtpVlansPruningEligible4k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansXmitJoined4k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined3k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansRcvJoined4k"))
)
if mibBuilder.loadTexts:
    vtp4kVlanGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    vtp4kVlanGroupRev1.setDescription("A collection of objects providing information for VLANS with VlanIndex from 1024 to 4095.")

vtpNotificationObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 21)
)
vtpNotificationObjectsGroup.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanPortLocalSegment")
)
if mibBuilder.loadTexts:
    vtpNotificationObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpNotificationObjectsGroup.setDescription("A collection of objects included in VTP notifications.")

vtpDot1qTunnelGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 22)
)
vtpDot1qTunnelGroup2.setObjects(
    ("CISCO-VTP-MIB", "vlanTrunkPortsDot1qTag")
)
if mibBuilder.loadTexts:
    vtpDot1qTunnelGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    vtpDot1qTunnelGroup2.setDescription("A collection of objects providing information for dot1qtunnel feature.")

vtpVlanNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 24)
)
vtpVlanNotifEnabledGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanCreatedNotifEnabled"),
        ("CISCO-VTP-MIB", "vtpVlanDeletedNotifEnabled"))
)
if mibBuilder.loadTexts:
    vtpVlanNotifEnabledGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanNotifEnabledGroup.setDescription("A collection of objects to indicate whether a certain group of notifications are enabled.")

vtpDiscoverGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 27)
)
vtpDiscoverGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpDiscoverAction"),
        ("CISCO-VTP-MIB", "vtpDiscoverStatus"),
        ("CISCO-VTP-MIB", "vtpLastDiscoverTime"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultIndex"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultDatabaseName"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultConflicting"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultDeviceId"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultPrimaryServer"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultRevNumber"),
        ("CISCO-VTP-MIB", "vtpDiscoverResultSystemName"))
)
if mibBuilder.loadTexts:
    vtpDiscoverGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpDiscoverGroup.setDescription("A collection of objects providing information of VTP discovery.")

vtpDatabaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 28)
)
vtpDatabaseGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpDatabaseName"),
        ("CISCO-VTP-MIB", "vtpDatabaseLocalMode"),
        ("CISCO-VTP-MIB", "vtpDatabaseRevNumber"),
        ("CISCO-VTP-MIB", "vtpDatabasePrimaryServer"),
        ("CISCO-VTP-MIB", "vtpDatabasePrimaryServerId"),
        ("CISCO-VTP-MIB", "vtpDatabaseTakeOverPrimary"),
        ("CISCO-VTP-MIB", "vtpDatabaseTakeOverPassword"))
)
if mibBuilder.loadTexts:
    vtpDatabaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpDatabaseGroup.setDescription("A collection of objects providing information of VTP databases.")

vtpAuthGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 29)
)
vtpAuthGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpAuthPassword"),
        ("CISCO-VTP-MIB", "vtpAuthPasswordType"),
        ("CISCO-VTP-MIB", "vtpAuthSecretKey"))
)
if mibBuilder.loadTexts:
    vtpAuthGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpAuthGroup.setDescription("A collection of objects providing information of VTP authentication mechanism.")

vtpInternalVlanGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 32)
)
vtpInternalVlanGrp.setObjects(
      *(("CISCO-VTP-MIB", "vtpInternalVlanAllocPolicy"),
        ("CISCO-VTP-MIB", "vtpInternalVlanOwner"))
)
if mibBuilder.loadTexts:
    vtpInternalVlanGrp.setStatus("current")
if mibBuilder.loadTexts:
    vtpInternalVlanGrp.setDescription("A collection of objects providing information of internal VLANs.")

vlanStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 33)
)
vlanStatsGroup.setObjects(
      *(("CISCO-VTP-MIB", "vlanStatsVlans"),
        ("CISCO-VTP-MIB", "vlanStatsExtendedVlans"),
        ("CISCO-VTP-MIB", "vlanStatsInternalVlans"),
        ("CISCO-VTP-MIB", "vlanStatsFreeVlans"))
)
if mibBuilder.loadTexts:
    vlanStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vlanStatsGroup.setDescription("A collection of objects providing VLAN statistics information in the system.")

vtpTrunkPruningGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 36)
)
vtpTrunkPruningGroup3.setObjects(
    ("CISCO-VTP-MIB", "managementDomainPruningStateOper")
)
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup3.setStatus("current")
if mibBuilder.loadTexts:
    vtpTrunkPruningGroup3.setDescription("A collection of objects providing information on operational VTP pruning state in a manamgement domain.")

vlanTrunkPortActiveVlansGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 38)
)
vlanTrunkPortActiveVlansGroup.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortVlansActiveFirst2k"),
        ("CISCO-VTP-MIB", "vlanTrunkPortVlansActiveSecond2k"))
)
if mibBuilder.loadTexts:
    vlanTrunkPortActiveVlansGroup.setStatus("current")
if mibBuilder.loadTexts:
    vlanTrunkPortActiveVlansGroup.setDescription("A collection of objects providing active vlan information for a trunking port in a management domain.")

vtpSourceInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 39)
)
vtpSourceInterfaceGroup.setObjects(
      *(("CISCO-VTP-MIB", "managementDomainAdminSrcIf"),
        ("CISCO-VTP-MIB", "managementDomainSourceOnlyMode"),
        ("CISCO-VTP-MIB", "managementDomainOperSrcIf"))
)
if mibBuilder.loadTexts:
    vtpSourceInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpSourceInterfaceGroup.setDescription("A collection of object providing the preferred source interface for the VTP IP updater address.")

vtpConfigFileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 40)
)
vtpConfigFileGroup.setObjects(
    ("CISCO-VTP-MIB", "managementDomainConfigFile")
)
if mibBuilder.loadTexts:
    vtpConfigFileGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpConfigFileGroup.setDescription("A collection of object providing the location of VTP configuration file.")

vtpVlanLocalShutdownGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 41)
)
vtpVlanLocalShutdownGroup.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanLocalShutdown")
)
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpVlanLocalShutdownGroup.setDescription("A collection of object providing the VLAN local shutdown state.")

vtpLocalUpdaterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 42)
)
vtpLocalUpdaterGroup.setObjects(
      *(("CISCO-VTP-MIB", "managementDomainLocalUpdaterType"),
        ("CISCO-VTP-MIB", "managementDomainLocalUpdater"))
)
if mibBuilder.loadTexts:
    vtpLocalUpdaterGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpLocalUpdaterGroup.setDescription("A collection of object providing the local updater IP address.")

vtpDeviceIdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 43)
)
vtpDeviceIdGroup.setObjects(
    ("CISCO-VTP-MIB", "managementDomainDeviceID")
)
if mibBuilder.loadTexts:
    vtpDeviceIdGroup.setStatus("current")
if mibBuilder.loadTexts:
    vtpDeviceIdGroup.setDescription("A collection of object providing the device id.")


# Notification objects

vtpConfigRevNumberError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 1)
)
vtpConfigRevNumberError.setObjects(
    ("CISCO-VTP-MIB", "managementDomainConfigRevNumber")
)
if mibBuilder.loadTexts:
    vtpConfigRevNumberError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigRevNumberError.setDescription("A configuration revision number error notification signifies that a device has incremented its vtpConfigRevNumberErrors counter. Generation of this notification is suppressed if the vtpNotificationsEnabled has the value 'false'. The device must throttle the generation of consecutive vtpConfigRevNumberError notifications so that there is at least a five-second gap between notification of this type. When notification are throttled, they are dropped, not queued for sending at a future time. (Note that 'generating' a notification means sending to all configured recipients.)")

vtpConfigDigestError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 2)
)
vtpConfigDigestError.setObjects(
    ("CISCO-VTP-MIB", "managementDomainConfigRevNumber")
)
if mibBuilder.loadTexts:
    vtpConfigDigestError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigDigestError.setDescription("A configuration digest error notification signifies that a device has incremented its vtpConfigDigestErrors counter. Generation of this notification is suppressed if the vtpNotificationsEnabled has the value 'false'. The device must throttle the generation of consecutive vtpConfigDigestError notifications so that there is at least a five-second gap between notification of this type. When notification are throttled, they are dropped, not queued for sending at a future time. (Note that 'generating' a notification means sending to all configured recipients.)")

vtpServerDisabled = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 3)
)
vtpServerDisabled.setObjects(
      *(("CISCO-VTP-MIB", "managementDomainConfigRevNumber"),
        ("CISCO-VTP-MIB", "vtpMaxVlanStorage"))
)
if mibBuilder.loadTexts:
    vtpServerDisabled.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpServerDisabled.setDescription("A VTP Server disabled notification is generated when the local system is no longer able to function as a VTP Server because the number of defined VLANs is greater than vtpMaxVlanStorage or the local system is not able to recover complete VTP information after a reboot. Generation of this notification is suppressed if the vtpNotificationsEnabled has the value 'false'.")

vtpMtuTooBig = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 4)
)
vtpMtuTooBig.setObjects(
      *(("CISCO-VTP-MIB", "vlanTrunkPortManagementDomain"),
        ("CISCO-VTP-MIB", "vtpVlanState"))
)
if mibBuilder.loadTexts:
    vtpMtuTooBig.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpMtuTooBig.setDescription("A VTP MTU tooBig notification is generated when a VLAN's MTU size is larger than can be supported either: - by one or more of its trunk ports: the included vtpVlanState has the value 'mtuTooBigForTrunk' and the included vlanTrunkPortManagementDomain is for the first (or only) trunk port, or - by the device itself: vtpVlanState has the value 'mtuTooBigForDevice' and any instance of vlanTrunkPortManagementDomain is included. Devices which have no trunk ports do not send vtpMtuTooBig notifications. Generation of this notification is suppressed if the vtpNotificationsEnabled has the value 'false'.")

vtpVersionOneDeviceDetected = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 6)
)
vtpVersionOneDeviceDetected.setObjects(
    ("CISCO-VTP-MIB", "vlanTrunkPortManagementDomain")
)
if mibBuilder.loadTexts:
    vtpVersionOneDeviceDetected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpVersionOneDeviceDetected.setDescription("A VTP version one device detected notification is generated by a device when: a) a management domain has been put into version 2 mode (as accessed by managementDomainVersionInUse). b) 15 minutes has passed since a). c) a version 1 PDU is detected on a trunk on the device that is in that management domain which has a lower revision number than the current configuration.")

vlanTrunkPortDynamicStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 7)
)
vlanTrunkPortDynamicStatusChange.setObjects(
    ("CISCO-VTP-MIB", "vlanTrunkPortDynamicStatus")
)
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vlanTrunkPortDynamicStatusChange.setDescription("A vlanTrunkPortDynamicStatusChange notification is generated by a device when the value of vlanTrunkPortDynamicStatus object has been changed.")

vtpLocalModeChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 8)
)
vtpLocalModeChanged.setObjects(
    ("CISCO-VTP-MIB", "managementDomainLocalMode")
)
if mibBuilder.loadTexts:
    vtpLocalModeChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpLocalModeChanged.setDescription("A vtpLocalModeChanged notification is generated by a device when the value of the object managementDomainLocalMode is changed.")

vtpVersionInUseChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 9)
)
vtpVersionInUseChanged.setObjects(
    ("CISCO-VTP-MIB", "managementDomainVersionInUse")
)
if mibBuilder.loadTexts:
    vtpVersionInUseChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpVersionInUseChanged.setDescription("A vtpVersionInUseChanged notification is generated by a device when the value of the object managementDomainVersionInUse is changed.")

vtpVlanCreated = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 10)
)
vtpVlanCreated.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanName")
)
if mibBuilder.loadTexts:
    vtpVlanCreated.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpVlanCreated.setDescription("A vtpVlanCreated notification is generated by a device when a VLAN is created.")

vtpVlanDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 11)
)
vtpVlanDeleted.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanName")
)
if mibBuilder.loadTexts:
    vtpVlanDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpVlanDeleted.setDescription("A vtpVlanDeleted notification is generated by a device when a VLAN is deleted.")

vtpVlanRingNumberConflict = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 12)
)
vtpVlanRingNumberConflict.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanRingNumber"),
        ("IF-MIB", "ifIndex"),
        ("CISCO-VTP-MIB", "vtpVlanPortLocalSegment"))
)
if mibBuilder.loadTexts:
    vtpVlanRingNumberConflict.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpVlanRingNumberConflict.setDescription("A VTP ring number configuration conflict notification is generated if, and only at the time when, a device learns of a conflict between: a) the ring number (vtpVlanPortLocalSegment) being used on a token ring segment attached to the port identified by ifIndex, and b) the VTP-obtained ring number (vtpVlanRingNumber) for the VLAN identified by vtpVlanIndex. When such a conflict occurs, the bridge port is put into an administrative down position until the conflict is resolved through local/network management intervention. This notification is only applicable to VLANs of type 'tokenRing'.")

vtpPruningStateOperChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 2, 0, 13)
)
vtpPruningStateOperChange.setObjects(
    ("CISCO-VTP-MIB", "managementDomainPruningStateOper")
)
if mibBuilder.loadTexts:
    vtpPruningStateOperChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpPruningStateOperChange.setDescription("A vtpPruningStateOperChange notification is generated by the device when the instance value of managementDomainPruningStateOper is changed.")


# Notifications groups

vtpConfigNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 6)
)
vtpConfigNotificationsGroup.setObjects(
      *(("CISCO-VTP-MIB", "vtpConfigDigestError"),
        ("CISCO-VTP-MIB", "vtpConfigRevNumberError"),
        ("CISCO-VTP-MIB", "vtpServerDisabled"),
        ("CISCO-VTP-MIB", "vtpMtuTooBig"),
        ("CISCO-VTP-MIB", "vtpVersionOneDeviceDetected"),
        ("CISCO-VTP-MIB", "vlanTrunkPortDynamicStatusChange"))
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup.setDescription("The notifications which a VTP implementation is required to implement. vtpConfigNotificationsGroup object is superseded by vtpConfigNotificationsGroupRev1, vtpConfigNotificationsGroup5.")

vtpConfigNotificationsGroup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 23)
)
vtpConfigNotificationsGroup2.setObjects(
      *(("CISCO-VTP-MIB", "vtpLocalModeChanged"),
        ("CISCO-VTP-MIB", "vtpVersionInUseChanged"))
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup2.setDescription("The notifications which a VTP implementation is required to implement.")

vtpConfigNotificationsGroup3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 25)
)
vtpConfigNotificationsGroup3.setObjects(
      *(("CISCO-VTP-MIB", "vtpVlanCreated"),
        ("CISCO-VTP-MIB", "vtpVlanDeleted"))
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup3.setDescription("The notifications implemented by a device which supports these features.")

vtpConfigNotificationsGroup4 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 26)
)
vtpConfigNotificationsGroup4.setObjects(
    ("CISCO-VTP-MIB", "vtpVlanRingNumberConflict")
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup4.setDescription("The notifications implemented by a device which supports these features.")

vtpConfigNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 30)
)
vtpConfigNotificationsGroupRev1.setObjects(
      *(("CISCO-VTP-MIB", "vtpConfigDigestError"),
        ("CISCO-VTP-MIB", "vtpConfigRevNumberError"),
        ("CISCO-VTP-MIB", "vtpVersionOneDeviceDetected"),
        ("CISCO-VTP-MIB", "vlanTrunkPortDynamicStatusChange"))
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroupRev1.setDescription("The notifications which a VTP implementation is required to implement.")

vtpConfigNotificationsGroup5 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 31)
)
vtpConfigNotificationsGroup5.setObjects(
      *(("CISCO-VTP-MIB", "vtpServerDisabled"),
        ("CISCO-VTP-MIB", "vtpMtuTooBig"))
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup5.setDescription("The additional notifications that may be related to a VTP implementation. vtpConfigNotificationsGroup5 object is superseded by vtpConfigNotificationsGroup6, vtpConfigNotificationsGroup7.")

vtpConfigNotificationsGroup6 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 34)
)
vtpConfigNotificationsGroup6.setObjects(
    ("CISCO-VTP-MIB", "vtpServerDisabled")
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup6.setDescription("The additional notifications that may be related to a VTP implementation.")

vtpConfigNotificationsGroup7 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 35)
)
vtpConfigNotificationsGroup7.setObjects(
    ("CISCO-VTP-MIB", "vtpMtuTooBig")
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup7.setDescription("The additional notifications that may be related to a VTP implementation.")

vtpConfigNotificationsGroup8 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 2, 37)
)
vtpConfigNotificationsGroup8.setObjects(
    ("CISCO-VTP-MIB", "vtpPruningStateOperChange")
)
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpConfigNotificationsGroup8.setDescription("The additional notifications for operational VTP pruning state change in a management domain.")


# Agent capabilities


# Module compliance

vtpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 1)
)
vtpMIBCompliance.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 2)
)
vtpMIBCompliance2.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance2.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 3)
)
vtpMIBCompliance3.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroup"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance3.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 4)
)
vtpMIBCompliance4.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroup"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance4.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 5)
)
vtpMIBCompliance5.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroup"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance5.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 6)
)
vtpMIBCompliance6.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance6.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 7)
)
vtpMIBCompliance7.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance7.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 8)
)
vtpMIBCompliance8.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpDot1qTunnelGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance8.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 9)
)
vtpMIBCompliance9.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance9.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 10)
)
vtpMIBCompliance10.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance10.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 11)
)
vtpMIBCompliance11.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance11.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 12)
)
vtpMIBCompliance12.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"),
        ("CISCO-VTP-MIB", "vtpInternalVlanGrp"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance12.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance12.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance13 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 13)
)
vtpMIBCompliance13.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"),
        ("CISCO-VTP-MIB", "vtpInternalVlanGrp"),
        ("CISCO-VTP-MIB", "vlanStatsGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup6"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup7"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance13.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance13.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance14 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 14)
)
vtpMIBCompliance14.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup2"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup3"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup2"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup4"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"),
        ("CISCO-VTP-MIB", "vtpInternalVlanGrp"),
        ("CISCO-VTP-MIB", "vlanStatsGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup6"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup7"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup8"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance14.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance14.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance15 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 15)
)
vtpMIBCompliance15.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup2"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup3"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup2"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup4"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"),
        ("CISCO-VTP-MIB", "vtpInternalVlanGrp"),
        ("CISCO-VTP-MIB", "vlanStatsGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup6"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup7"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup8"),
        ("CISCO-VTP-MIB", "vlanTrunkPortActiveVlansGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance15.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance15.setDescription("The compliance statement for VTP implementations.")

vtpMIBCompliance16 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 46, 3, 1, 16)
)
vtpMIBCompliance16.setObjects(
      *(("CISCO-VTP-MIB", "vtpBasicGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroupRev1"),
        ("CISCO-VTP-MIB", "vtpStatsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup"),
        ("CISCO-VTP-MIB", "vtpVersion2BasicGroup"),
        ("CISCO-VTP-MIB", "vtpNotificationObjectsGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup2"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup"),
        ("CISCO-VTP-MIB", "vtpTrunkPortGroup3"),
        ("CISCO-VTP-MIB", "vtp4kVlanGroupRev1"),
        ("CISCO-VTP-MIB", "vtpVlanIfIndexGroup"),
        ("CISCO-VTP-MIB", "vtpVlanInfoEditGroup2"),
        ("CISCO-VTP-MIB", "vtpVlanNotifEnabledGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup2"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup4"),
        ("CISCO-VTP-MIB", "vtpDiscoverGroup"),
        ("CISCO-VTP-MIB", "vtpDatabaseGroup"),
        ("CISCO-VTP-MIB", "vtpAuthGroup"),
        ("CISCO-VTP-MIB", "vtpInternalVlanGrp"),
        ("CISCO-VTP-MIB", "vlanStatsGroup"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup6"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup7"),
        ("CISCO-VTP-MIB", "vtpTrunkPruningGroup3"),
        ("CISCO-VTP-MIB", "vtpConfigNotificationsGroup8"),
        ("CISCO-VTP-MIB", "vlanTrunkPortActiveVlansGroup"),
        ("CISCO-VTP-MIB", "vtpSourceInterfaceGroup"),
        ("CISCO-VTP-MIB", "vtpConfigFileGroup"),
        ("CISCO-VTP-MIB", "vtpVlanLocalShutdownGroup"),
        ("CISCO-VTP-MIB", "vtpLocalUpdaterGroup"),
        ("CISCO-VTP-MIB", "vtpDeviceIdGroup"))
)
if mibBuilder.loadTexts:
    vtpMIBCompliance16.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vtpMIBCompliance16.setDescription("The compliance statement for VTP implementations.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VTP-MIB",
    **{"VlanIndex": VlanIndex,
       "ManagementDomainIndex": ManagementDomainIndex,
       "VlanType": VlanType,
       "VlanTypeExt": VlanTypeExt,
       "ciscoVtpMIB": ciscoVtpMIB,
       "vtpMIBObjects": vtpMIBObjects,
       "vtpStatus": vtpStatus,
       "vtpVersion": vtpVersion,
       "vtpMaxVlanStorage": vtpMaxVlanStorage,
       "vtpNotificationsEnabled": vtpNotificationsEnabled,
       "vtpVlanCreatedNotifEnabled": vtpVlanCreatedNotifEnabled,
       "vtpVlanDeletedNotifEnabled": vtpVlanDeletedNotifEnabled,
       "vlanManagementDomains": vlanManagementDomains,
       "managementDomainTable": managementDomainTable,
       "managementDomainEntry": managementDomainEntry,
       "managementDomainIndex": managementDomainIndex,
       "managementDomainName": managementDomainName,
       "managementDomainLocalMode": managementDomainLocalMode,
       "managementDomainConfigRevNumber": managementDomainConfigRevNumber,
       "managementDomainLastUpdater": managementDomainLastUpdater,
       "managementDomainLastChange": managementDomainLastChange,
       "managementDomainRowStatus": managementDomainRowStatus,
       "managementDomainTftpServer": managementDomainTftpServer,
       "managementDomainTftpPathname": managementDomainTftpPathname,
       "managementDomainPruningState": managementDomainPruningState,
       "managementDomainVersionInUse": managementDomainVersionInUse,
       "managementDomainPruningStateOper": managementDomainPruningStateOper,
       "managementDomainAdminSrcIf": managementDomainAdminSrcIf,
       "managementDomainSourceOnlyMode": managementDomainSourceOnlyMode,
       "managementDomainOperSrcIf": managementDomainOperSrcIf,
       "managementDomainConfigFile": managementDomainConfigFile,
       "managementDomainLocalUpdaterType": managementDomainLocalUpdaterType,
       "managementDomainLocalUpdater": managementDomainLocalUpdater,
       "managementDomainDeviceID": managementDomainDeviceID,
       "vlanInfo": vlanInfo,
       "vtpVlanTable": vtpVlanTable,
       "vtpVlanEntry": vtpVlanEntry,
       "vtpVlanIndex": vtpVlanIndex,
       "vtpVlanState": vtpVlanState,
       "vtpVlanType": vtpVlanType,
       "vtpVlanName": vtpVlanName,
       "vtpVlanMtu": vtpVlanMtu,
       "vtpVlanDot10Said": vtpVlanDot10Said,
       "vtpVlanRingNumber": vtpVlanRingNumber,
       "vtpVlanBridgeNumber": vtpVlanBridgeNumber,
       "vtpVlanStpType": vtpVlanStpType,
       "vtpVlanParentVlan": vtpVlanParentVlan,
       "vtpVlanTranslationalVlan1": vtpVlanTranslationalVlan1,
       "vtpVlanTranslationalVlan2": vtpVlanTranslationalVlan2,
       "vtpVlanBridgeType": vtpVlanBridgeType,
       "vtpVlanAreHopCount": vtpVlanAreHopCount,
       "vtpVlanSteHopCount": vtpVlanSteHopCount,
       "vtpVlanIsCRFBackup": vtpVlanIsCRFBackup,
       "vtpVlanTypeExt": vtpVlanTypeExt,
       "vtpVlanIfIndex": vtpVlanIfIndex,
       "internalVlanInfo": internalVlanInfo,
       "vtpInternalVlanAllocPolicy": vtpInternalVlanAllocPolicy,
       "vtpInternalVlanTable": vtpInternalVlanTable,
       "vtpInternalVlanEntry": vtpInternalVlanEntry,
       "vtpInternalVlanOwner": vtpInternalVlanOwner,
       "vlanEdit": vlanEdit,
       "vtpEditControlTable": vtpEditControlTable,
       "vtpEditControlEntry": vtpEditControlEntry,
       "vtpVlanEditOperation": vtpVlanEditOperation,
       "vtpVlanApplyStatus": vtpVlanApplyStatus,
       "vtpVlanEditBufferOwner": vtpVlanEditBufferOwner,
       "vtpVlanEditConfigRevNumber": vtpVlanEditConfigRevNumber,
       "vtpVlanEditModifiedVlan": vtpVlanEditModifiedVlan,
       "vtpVlanEditTable": vtpVlanEditTable,
       "vtpVlanEditEntry": vtpVlanEditEntry,
       "vtpVlanEditIndex": vtpVlanEditIndex,
       "vtpVlanEditState": vtpVlanEditState,
       "vtpVlanEditType": vtpVlanEditType,
       "vtpVlanEditName": vtpVlanEditName,
       "vtpVlanEditMtu": vtpVlanEditMtu,
       "vtpVlanEditDot10Said": vtpVlanEditDot10Said,
       "vtpVlanEditRingNumber": vtpVlanEditRingNumber,
       "vtpVlanEditBridgeNumber": vtpVlanEditBridgeNumber,
       "vtpVlanEditStpType": vtpVlanEditStpType,
       "vtpVlanEditParentVlan": vtpVlanEditParentVlan,
       "vtpVlanEditRowStatus": vtpVlanEditRowStatus,
       "vtpVlanEditTranslationalVlan1": vtpVlanEditTranslationalVlan1,
       "vtpVlanEditTranslationalVlan2": vtpVlanEditTranslationalVlan2,
       "vtpVlanEditBridgeType": vtpVlanEditBridgeType,
       "vtpVlanEditAreHopCount": vtpVlanEditAreHopCount,
       "vtpVlanEditSteHopCount": vtpVlanEditSteHopCount,
       "vtpVlanEditIsCRFBackup": vtpVlanEditIsCRFBackup,
       "vtpVlanEditTypeExt": vtpVlanEditTypeExt,
       "vtpVlanEditTypeExt2": vtpVlanEditTypeExt2,
       "vtpVlanLocalShutdownTable": vtpVlanLocalShutdownTable,
       "vtpVlanLocalShutdownEntry": vtpVlanLocalShutdownEntry,
       "vtpVlanLocalShutdown": vtpVlanLocalShutdown,
       "vtpStats": vtpStats,
       "vtpStatsTable": vtpStatsTable,
       "vtpStatsEntry": vtpStatsEntry,
       "vtpInSummaryAdverts": vtpInSummaryAdverts,
       "vtpInSubsetAdverts": vtpInSubsetAdverts,
       "vtpInAdvertRequests": vtpInAdvertRequests,
       "vtpOutSummaryAdverts": vtpOutSummaryAdverts,
       "vtpOutSubsetAdverts": vtpOutSubsetAdverts,
       "vtpOutAdvertRequests": vtpOutAdvertRequests,
       "vtpConfigRevNumberErrors": vtpConfigRevNumberErrors,
       "vtpConfigDigestErrors": vtpConfigDigestErrors,
       "vlanTrunkPorts": vlanTrunkPorts,
       "vlanTrunkPortTable": vlanTrunkPortTable,
       "vlanTrunkPortEntry": vlanTrunkPortEntry,
       "vlanTrunkPortIfIndex": vlanTrunkPortIfIndex,
       "vlanTrunkPortManagementDomain": vlanTrunkPortManagementDomain,
       "vlanTrunkPortEncapsulationType": vlanTrunkPortEncapsulationType,
       "vlanTrunkPortVlansEnabled": vlanTrunkPortVlansEnabled,
       "vlanTrunkPortNativeVlan": vlanTrunkPortNativeVlan,
       "vlanTrunkPortRowStatus": vlanTrunkPortRowStatus,
       "vlanTrunkPortInJoins": vlanTrunkPortInJoins,
       "vlanTrunkPortOutJoins": vlanTrunkPortOutJoins,
       "vlanTrunkPortOldAdverts": vlanTrunkPortOldAdverts,
       "vlanTrunkPortVlansPruningEligible": vlanTrunkPortVlansPruningEligible,
       "vlanTrunkPortVlansXmitJoined": vlanTrunkPortVlansXmitJoined,
       "vlanTrunkPortVlansRcvJoined": vlanTrunkPortVlansRcvJoined,
       "vlanTrunkPortDynamicState": vlanTrunkPortDynamicState,
       "vlanTrunkPortDynamicStatus": vlanTrunkPortDynamicStatus,
       "vlanTrunkPortVtpEnabled": vlanTrunkPortVtpEnabled,
       "vlanTrunkPortEncapsulationOperType": vlanTrunkPortEncapsulationOperType,
       "vlanTrunkPortVlansEnabled2k": vlanTrunkPortVlansEnabled2k,
       "vlanTrunkPortVlansEnabled3k": vlanTrunkPortVlansEnabled3k,
       "vlanTrunkPortVlansEnabled4k": vlanTrunkPortVlansEnabled4k,
       "vtpVlansPruningEligible2k": vtpVlansPruningEligible2k,
       "vtpVlansPruningEligible3k": vtpVlansPruningEligible3k,
       "vtpVlansPruningEligible4k": vtpVlansPruningEligible4k,
       "vlanTrunkPortVlansXmitJoined2k": vlanTrunkPortVlansXmitJoined2k,
       "vlanTrunkPortVlansXmitJoined3k": vlanTrunkPortVlansXmitJoined3k,
       "vlanTrunkPortVlansXmitJoined4k": vlanTrunkPortVlansXmitJoined4k,
       "vlanTrunkPortVlansRcvJoined2k": vlanTrunkPortVlansRcvJoined2k,
       "vlanTrunkPortVlansRcvJoined3k": vlanTrunkPortVlansRcvJoined3k,
       "vlanTrunkPortVlansRcvJoined4k": vlanTrunkPortVlansRcvJoined4k,
       "vlanTrunkPortDot1qTunnel": vlanTrunkPortDot1qTunnel,
       "vlanTrunkPortVlansActiveFirst2k": vlanTrunkPortVlansActiveFirst2k,
       "vlanTrunkPortVlansActiveSecond2k": vlanTrunkPortVlansActiveSecond2k,
       "vlanTrunkPortSetSerialNo": vlanTrunkPortSetSerialNo,
       "vlanTrunkPortsDot1qTag": vlanTrunkPortsDot1qTag,
       "vtpDiscover": vtpDiscover,
       "vtpDiscoverTable": vtpDiscoverTable,
       "vtpDiscoverEntry": vtpDiscoverEntry,
       "vtpDiscoverAction": vtpDiscoverAction,
       "vtpDiscoverStatus": vtpDiscoverStatus,
       "vtpLastDiscoverTime": vtpLastDiscoverTime,
       "vtpDiscoverResultTable": vtpDiscoverResultTable,
       "vtpDiscoverResultEntry": vtpDiscoverResultEntry,
       "vtpDiscoverResultIndex": vtpDiscoverResultIndex,
       "vtpDiscoverResultDatabaseName": vtpDiscoverResultDatabaseName,
       "vtpDiscoverResultConflicting": vtpDiscoverResultConflicting,
       "vtpDiscoverResultDeviceId": vtpDiscoverResultDeviceId,
       "vtpDiscoverResultPrimaryServer": vtpDiscoverResultPrimaryServer,
       "vtpDiscoverResultRevNumber": vtpDiscoverResultRevNumber,
       "vtpDiscoverResultSystemName": vtpDiscoverResultSystemName,
       "vtpDatabase": vtpDatabase,
       "vtpDatabaseTable": vtpDatabaseTable,
       "vtpDatabaseEntry": vtpDatabaseEntry,
       "vtpDatabaseIndex": vtpDatabaseIndex,
       "vtpDatabaseName": vtpDatabaseName,
       "vtpDatabaseLocalMode": vtpDatabaseLocalMode,
       "vtpDatabaseRevNumber": vtpDatabaseRevNumber,
       "vtpDatabasePrimaryServer": vtpDatabasePrimaryServer,
       "vtpDatabasePrimaryServerId": vtpDatabasePrimaryServerId,
       "vtpDatabaseTakeOverPrimary": vtpDatabaseTakeOverPrimary,
       "vtpDatabaseTakeOverPassword": vtpDatabaseTakeOverPassword,
       "vtpAuthentication": vtpAuthentication,
       "vtpAuthenticationTable": vtpAuthenticationTable,
       "vtpAuthEntry": vtpAuthEntry,
       "vtpAuthPassword": vtpAuthPassword,
       "vtpAuthPasswordType": vtpAuthPasswordType,
       "vtpAuthSecretKey": vtpAuthSecretKey,
       "vlanStatistics": vlanStatistics,
       "vlanStatsVlans": vlanStatsVlans,
       "vlanStatsExtendedVlans": vlanStatsExtendedVlans,
       "vlanStatsInternalVlans": vlanStatsInternalVlans,
       "vlanStatsFreeVlans": vlanStatsFreeVlans,
       "vtpNotifications": vtpNotifications,
       "vtpNotificationsPrefix": vtpNotificationsPrefix,
       "vtpConfigRevNumberError": vtpConfigRevNumberError,
       "vtpConfigDigestError": vtpConfigDigestError,
       "vtpServerDisabled": vtpServerDisabled,
       "vtpMtuTooBig": vtpMtuTooBig,
       "vtpVersionOneDeviceDetected": vtpVersionOneDeviceDetected,
       "vlanTrunkPortDynamicStatusChange": vlanTrunkPortDynamicStatusChange,
       "vtpLocalModeChanged": vtpLocalModeChanged,
       "vtpVersionInUseChanged": vtpVersionInUseChanged,
       "vtpVlanCreated": vtpVlanCreated,
       "vtpVlanDeleted": vtpVlanDeleted,
       "vtpVlanRingNumberConflict": vtpVlanRingNumberConflict,
       "vtpPruningStateOperChange": vtpPruningStateOperChange,
       "vtpNotificationsObjects": vtpNotificationsObjects,
       "vtpVlanPortLocalSegment": vtpVlanPortLocalSegment,
       "vtpMIBConformance": vtpMIBConformance,
       "vtpMIBCompliances": vtpMIBCompliances,
       "vtpMIBCompliance": vtpMIBCompliance,
       "vtpMIBCompliance2": vtpMIBCompliance2,
       "vtpMIBCompliance3": vtpMIBCompliance3,
       "vtpMIBCompliance4": vtpMIBCompliance4,
       "vtpMIBCompliance5": vtpMIBCompliance5,
       "vtpMIBCompliance6": vtpMIBCompliance6,
       "vtpMIBCompliance7": vtpMIBCompliance7,
       "vtpMIBCompliance8": vtpMIBCompliance8,
       "vtpMIBCompliance9": vtpMIBCompliance9,
       "vtpMIBCompliance10": vtpMIBCompliance10,
       "vtpMIBCompliance11": vtpMIBCompliance11,
       "vtpMIBCompliance12": vtpMIBCompliance12,
       "vtpMIBCompliance13": vtpMIBCompliance13,
       "vtpMIBCompliance14": vtpMIBCompliance14,
       "vtpMIBCompliance15": vtpMIBCompliance15,
       "vtpMIBCompliance16": vtpMIBCompliance16,
       "vtpMIBGroups": vtpMIBGroups,
       "vtpBasicGroup": vtpBasicGroup,
       "vtpStatsGroup": vtpStatsGroup,
       "vtpTrunkPortGroup": vtpTrunkPortGroup,
       "vtpConfigNotificationsGroup": vtpConfigNotificationsGroup,
       "vtpTrunkPruningGroup": vtpTrunkPruningGroup,
       "vtpTrunkPruningGroup2": vtpTrunkPruningGroup2,
       "vtpTrunkPortGroup2": vtpTrunkPortGroup2,
       "vtpVersion2BasicGroup": vtpVersion2BasicGroup,
       "vtpVlanInfoGroup": vtpVlanInfoGroup,
       "vtpVlanInfoEditGroup": vtpVlanInfoEditGroup,
       "vtpTrunkPortGroup3": vtpTrunkPortGroup3,
       "vtp4kVlanGroup": vtp4kVlanGroup,
       "vtpDot1qTunnelGroup": vtpDot1qTunnelGroup,
       "vtpVlanIfIndexGroup": vtpVlanIfIndexGroup,
       "vtpVlanInfoEditGroup2": vtpVlanInfoEditGroup2,
       "vtp4kVlanGroupRev1": vtp4kVlanGroupRev1,
       "vtpNotificationObjectsGroup": vtpNotificationObjectsGroup,
       "vtpDot1qTunnelGroup2": vtpDot1qTunnelGroup2,
       "vtpConfigNotificationsGroup2": vtpConfigNotificationsGroup2,
       "vtpVlanNotifEnabledGroup": vtpVlanNotifEnabledGroup,
       "vtpConfigNotificationsGroup3": vtpConfigNotificationsGroup3,
       "vtpConfigNotificationsGroup4": vtpConfigNotificationsGroup4,
       "vtpDiscoverGroup": vtpDiscoverGroup,
       "vtpDatabaseGroup": vtpDatabaseGroup,
       "vtpAuthGroup": vtpAuthGroup,
       "vtpConfigNotificationsGroupRev1": vtpConfigNotificationsGroupRev1,
       "vtpConfigNotificationsGroup5": vtpConfigNotificationsGroup5,
       "vtpInternalVlanGrp": vtpInternalVlanGrp,
       "vlanStatsGroup": vlanStatsGroup,
       "vtpConfigNotificationsGroup6": vtpConfigNotificationsGroup6,
       "vtpConfigNotificationsGroup7": vtpConfigNotificationsGroup7,
       "vtpTrunkPruningGroup3": vtpTrunkPruningGroup3,
       "vtpConfigNotificationsGroup8": vtpConfigNotificationsGroup8,
       "vlanTrunkPortActiveVlansGroup": vlanTrunkPortActiveVlansGroup,
       "vtpSourceInterfaceGroup": vtpSourceInterfaceGroup,
       "vtpConfigFileGroup": vtpConfigFileGroup,
       "vtpVlanLocalShutdownGroup": vtpVlanLocalShutdownGroup,
       "vtpLocalUpdaterGroup": vtpLocalUpdaterGroup,
       "vtpDeviceIdGroup": vtpDeviceIdGroup}
)
