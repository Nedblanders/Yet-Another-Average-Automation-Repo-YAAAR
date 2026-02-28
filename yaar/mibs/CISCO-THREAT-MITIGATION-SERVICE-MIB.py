# SNMP MIB module (CISCO-THREAT-MITIGATION-SERVICE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-THREAT-MITIGATION-SERVICE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:34 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoThreatMitigationServiceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603)
)
if mibBuilder.loadTexts:
    ciscoThreatMitigationServiceMIB.setRevisions(
        ("2007-01-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoThreatMitigationServiceMIB.setLastUpdated("200701090000Z")
if mibBuilder.loadTexts:
    ciscoThreatMitigationServiceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoThreatMitigationServiceMIB.setContactInfo("Cisco Systems Customer Service Postal:170 W. Tasman Drive San Jose, CA 95134 USA Tel:+1 800 553-NETS E-mail:cs-tms@cisco.com")
if mibBuilder.loadTexts:
    ciscoThreatMitigationServiceMIB.setDescription(" This MIB provides management information about the Threat Mitigation Service(TMS) entity named 'Consumer'. TMS is part of Cisco's Network Infection Containment (NIC) security framework. The MIB is expected to be implemented on all entities that act as TMS consumers. The NIC framework deals with threat mitigation. The NIC architecture consists of controllers and one or more consumers registered with these controllers. The controller is responsible for detecting threats and conveying the information about the same to one or more consumers that could be the potential targets of the detected threat. Upon receiving the information about the threat from the controller, the consumer responds with appropriate mitigation actions according to the policies configured on it and as indicated in the threat notification message. TMS protocol is used for distribution and management of threat related information from the controller to consumers. TMS runs over TIDP layer which is used as distribution layer. TIDP layer provides a secured connection between the controller and the consumers. TIDP also provides group management services. Each consumer needs to participate in a TIDP group in order to receive threat notification message from controller in that TIDP group. To participate in a TIDP group consumer needs to register with the controller of that group, from which it intends to receive threat messages. When the controller needs to distribute the information about a threat to one or more target TIDP groups or to one particular consumer in a TIDP group, it delivers the information to the respective entities through TMS protocol messages. Upon receiving the threat notification message, consumer determines the appropriate mitigation action to be executed, with the corresponding action parameters, based on the configuration and information available in threat message. The respective action is then executed. The state of threat is set according to the result of enforcement action, e.g., upon successful application of enforcement action it is marked as Active. The consumer then responds to the controller with the results of the mitigation action carried out for the threat. GLOSSARY -------- Active Threat : A threat is active on a consumer if mitigation action corresponding to the threat has been enforced successfully. Inactive Threat : A threat is inactive on a consumer if mitigation action corresponding to the threat has been undone successfully. ACL : Access Control List is the list of rules which are used to filter or classify packets based on protocol parameters. ACL drop : ACL drop action refers to the drop action taken on packets matching any of the filters in the access list. DSCP : Differentiated Service Code Point is same as 'Type of Service' field in IP header, used in reference to quality of service. FPM : Flexible Packet Matching is a framework which provides packet filtering based on pattern at any offset in the packet. FPM drop : FPM drop action refers to the drop action taken on packet filtered by FPM. TCDF : Traffic Classification Definition File gives the XML description of traffic class. TIDP : Threat Information Distribution Protocol is a distribution protocol, which provides a secured connectivity between network devices. It also provides a group management function. TIDP group : A closed group of network devices which share authentication and encryption keys for message exchange. TMS : TMS protocol provides information about threats and the mitigation action required for the threats in a TIDP network. TIDP network : TIDP network comprises of one or more TIDP groups.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CTmsConsumerState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual description represents the state of the consumer. The semantics are as follows. disabled(1) Consumer is disabled. enabled(2) Consumer is enabled. "


class CTmsConsumerRegistrationStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("notRegistered", 1),
          ("registrationRequestSent", 2),
          ("registered", 3),
          ("registrationFailed", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual description represents the status of registration of consumer with the controller. The semantics are as follows. notRegistered(1) Consumer is not registered to the controller. registrationRequestSent(2) A registration request has been sent to the controller and consumer is waiting for the response. registered(3) Consumer is registered with the controller. registrationFailed(4) The most recent registration attempt has failed. "


class CTmsThreatStatus(TextualConvention, Integer32):
    status = "current"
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("active", 2),
          ("inactive", 3),
          ("created", 4),
          ("pending", 5),
          ("activationFailed", 6),
          ("inactivationFailed", 7),
          ("deleted", 8))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the status of the threat received from a controller in a TIDP group on the consumer. unknown(1) Unknown state. active(2) Threat is successfully activated, i.e. mitigation action has been successfully enforced. inactive(3) Threat is inactivated by controller, i.e. mitigation action is not enforced. created(4) Consumer has recorded the information about the threat mitigation action enforcement and other processing pending for successful activation. pending(5) Mitigation action initiated and waiting for the result. activationFailed(6) Threat activation failed. inactivationFailed(7) Inactivation of threat failed. deleted(8) Threat mitigation is removed from the consumer. "


class CTmsActionType(TextualConvention, Integer32):
    status = "current"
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("ignore", 1),
          ("aclDrop", 2),
          ("fpmDrop", 3),
          ("redirect", 4),
          ("police", 5),
          ("setIPDscp", 6),
          ("localException", 7),
          ("quarantine", 8))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the types of actions that can be applied to mitigate a threat. ignore(1) No action, threat ignored. aclDrop(2) ACL drop action. fpmDrop(3) FPM drop. redirect(4) Redirect traffic to a particular host. police(5) Police the traffic. setIPDscp(6) Set the DSCP in IP header of packet to a specific value. localException(7) Local exception enforced for the threat. quarantine(8) Quarantine the infected host. "


class CTmsActionParamIdType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("noParams", 1),
          ("cir", 2),
          ("bir", 3),
          ("be", 4),
          ("nexthop", 5),
          ("dscpVal", 6),
          ("vlanId", 7))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the type of action parameters. The semantics are as follows. noParams(1), No parameters required for the action. cir(2), police : Committed information rate. bir(3), police : Peak information rate. be(4), police : Excess burst. nexthop(5), redirect : Address of host to redirect the traffic to. dscpVal(6), setIpDscp : DSCP value in IP header to be set to. vlanId(7) Quarantine : Quarantine the host to this vlan. "


class CTmsActionParamType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unsigned", 1),
          ("networkAddress", 2),
          ("string", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the type of the action parameter. The semantics as follows. unsigned(1), Unsigned integer. networkAddress(2), represents a network address e,g, IPv4 and IPv6 address. string(3) A sequence of octets. "


# MIB Managed Objects in the order of their OIDs

_CiscoTmsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTmsMIBNotifs = _CiscoTmsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 0)
)
_CiscoTmsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTmsMIBObjects = _CiscoTmsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1)
)
_CiTmsConsumerGlobals_ObjectIdentity = ObjectIdentity
ciTmsConsumerGlobals = _CiTmsConsumerGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1)
)


class _CiTmsActiveThreats_Type(Unsigned32):
    """Custom type ciTmsActiveThreats based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsActiveThreats_Type.__name__ = "Unsigned32"
_CiTmsActiveThreats_Object = MibScalar
ciTmsActiveThreats = _CiTmsActiveThreats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 1),
    _CiTmsActiveThreats_Type()
)
ciTmsActiveThreats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsActiveThreats.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsActiveThreats.setDescription("This object represents the total number of active threats in the consumer.")


class _CiTmsInActiveThreats_Type(Unsigned32):
    """Custom type ciTmsInActiveThreats based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsInActiveThreats_Type.__name__ = "Unsigned32"
_CiTmsInActiveThreats_Object = MibScalar
ciTmsInActiveThreats = _CiTmsInActiveThreats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 2),
    _CiTmsInActiveThreats_Type()
)
ciTmsInActiveThreats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsInActiveThreats.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsInActiveThreats.setDescription("This object represents the total number of inactive threats in the consumer.")


class _CiTmsConsumerDeviceId_Type(SnmpAdminString):
    """Custom type ciTmsConsumerDeviceId based on SnmpAdminString"""
    defaultValue = OctetString("")


_CiTmsConsumerDeviceId_Type.__name__ = "SnmpAdminString"
_CiTmsConsumerDeviceId_Object = MibScalar
ciTmsConsumerDeviceId = _CiTmsConsumerDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 3),
    _CiTmsConsumerDeviceId_Type()
)
ciTmsConsumerDeviceId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsConsumerDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsConsumerDeviceId.setDescription("This object is used for configuring the name of the consumer. This could be any generic string, e.g. 'Consumer-1'.")


class _CiTmsGroupsMaxEntries_Type(Unsigned32):
    """Custom type ciTmsGroupsMaxEntries based on Unsigned32"""
    defaultValue = 32767

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsGroupsMaxEntries_Type.__name__ = "Unsigned32"
_CiTmsGroupsMaxEntries_Object = MibScalar
ciTmsGroupsMaxEntries = _CiTmsGroupsMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 4),
    _CiTmsGroupsMaxEntries_Type()
)
ciTmsGroupsMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsGroupsMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupsMaxEntries.setDescription("This object represents the maximum number of rows in ciTmsGroupTable.")


class _CiTmsThreatsMaxEntries_Type(Unsigned32):
    """Custom type ciTmsThreatsMaxEntries based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsThreatsMaxEntries_Type.__name__ = "Unsigned32"
_CiTmsThreatsMaxEntries_Object = MibScalar
ciTmsThreatsMaxEntries = _CiTmsThreatsMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 5),
    _CiTmsThreatsMaxEntries_Type()
)
ciTmsThreatsMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsThreatsMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatsMaxEntries.setDescription("This object represents the maximum number of rows in ciTmsThreatTable.")


class _CiTmsThreatActionMaxEntries_Type(Unsigned32):
    """Custom type ciTmsThreatActionMaxEntries based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsThreatActionMaxEntries_Type.__name__ = "Unsigned32"
_CiTmsThreatActionMaxEntries_Object = MibScalar
ciTmsThreatActionMaxEntries = _CiTmsThreatActionMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 6),
    _CiTmsThreatActionMaxEntries_Type()
)
ciTmsThreatActionMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsThreatActionMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionMaxEntries.setDescription("This object represents the maximum number of rows in ciTmsThreatActionTable.")


class _CiTmsInterfaceMaxEntries_Type(Unsigned32):
    """Custom type ciTmsInterfaceMaxEntries based on Unsigned32"""
    defaultValue = 65535

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsInterfaceMaxEntries_Type.__name__ = "Unsigned32"
_CiTmsInterfaceMaxEntries_Object = MibScalar
ciTmsInterfaceMaxEntries = _CiTmsInterfaceMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 7),
    _CiTmsInterfaceMaxEntries_Type()
)
ciTmsInterfaceMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsInterfaceMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsInterfaceMaxEntries.setDescription("This object represents the maximum number of rows in ciTmsThreatInterfaceTable.")
_CiTmsConsumerState_Type = CTmsConsumerState
_CiTmsConsumerState_Object = MibScalar
ciTmsConsumerState = _CiTmsConsumerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 1, 8),
    _CiTmsConsumerState_Type()
)
ciTmsConsumerState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsConsumerState.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsConsumerState.setDescription("This object represents the current state of the consumer.")
_CiTmsConsumerGroup_ObjectIdentity = ObjectIdentity
ciTmsConsumerGroup = _CiTmsConsumerGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2)
)
_CiTmsGroupTable_Object = MibTable
ciTmsGroupTable = _CiTmsGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciTmsGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupTable.setDescription("Consumer can participate in one of more TIDP groups, each group having one or more controllers. The table represents the list of controllers in a particular group. A row is added to the table when a controller's IP address is added to the list of known controllers. A row is deleted from the table when a controller's IP address is removed from the list of known controllers.")
_CiTmsGroupEntry_Object = MibTableRow
ciTmsGroupEntry = _CiTmsGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1)
)
ciTmsGroupEntry.setIndexNames(
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIpType"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIp"),
)
if mibBuilder.loadTexts:
    ciTmsGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupEntry.setDescription("Each entry represents a conceptual row in ciTmsGroupTable and corresponds to the information about the controller and TIDP group a consumer is registered with.")


class _CiTmsGroupId_Type(Unsigned32):
    """Custom type ciTmsGroupId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiTmsGroupId_Type.__name__ = "Unsigned32"
_CiTmsGroupId_Object = MibTableColumn
ciTmsGroupId = _CiTmsGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 1),
    _CiTmsGroupId_Type()
)
ciTmsGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsGroupId.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupId.setDescription("This object represents the TIDP group Id.")
_CiTmsControllerIpType_Type = InetAddressType
_CiTmsControllerIpType_Object = MibTableColumn
ciTmsControllerIpType = _CiTmsControllerIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 2),
    _CiTmsControllerIpType_Type()
)
ciTmsControllerIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsControllerIpType.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsControllerIpType.setDescription("This object represents the type of the network address available through ciTmsControllerIp.")
_CiTmsControllerIp_Type = InetAddress
_CiTmsControllerIp_Object = MibTableColumn
ciTmsControllerIp = _CiTmsControllerIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 3),
    _CiTmsControllerIp_Type()
)
ciTmsControllerIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsControllerIp.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsControllerIp.setDescription("This object represents the network address of the controller. The type of the address is represented by ciTmsControllerIpType.")
_CiTmsGroupConsumerRegStatus_Type = CTmsConsumerRegistrationStatus
_CiTmsGroupConsumerRegStatus_Object = MibTableColumn
ciTmsGroupConsumerRegStatus = _CiTmsGroupConsumerRegStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 4),
    _CiTmsGroupConsumerRegStatus_Type()
)
ciTmsGroupConsumerRegStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsGroupConsumerRegStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupConsumerRegStatus.setDescription("This object represents the status of consumer's registration with the controller in a TIDP group.")


class _CiTmsGroupNotifEnable_Type(TruthValue):
    """Custom type ciTmsGroupNotifEnable based on TruthValue"""
    defaultValue = 2


_CiTmsGroupNotifEnable_Type.__name__ = "TruthValue"
_CiTmsGroupNotifEnable_Object = MibTableColumn
ciTmsGroupNotifEnable = _CiTmsGroupNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 5),
    _CiTmsGroupNotifEnable_Type()
)
ciTmsGroupNotifEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciTmsGroupNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupNotifEnable.setDescription("This object indicates whether following notifications should be generated for a group : 1. ciscoTmsControllerUnreachable 2. ciscoTmsThreatStatusChange 3. ciscoTmsMitigationActionFailed Setting this object to 'true' enables the group level notifications, while setting it to 'false' disables the group level notifications.")


class _CiTmsGroupStorageType_Type(StorageType):
    """Custom type ciTmsGroupStorageType based on StorageType"""
    defaultValue = 3


_CiTmsGroupStorageType_Type.__name__ = "StorageType"
_CiTmsGroupStorageType_Object = MibTableColumn
ciTmsGroupStorageType = _CiTmsGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 6),
    _CiTmsGroupStorageType_Type()
)
ciTmsGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciTmsGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupStorageType.setDescription("The storage type for this conceptual row.")
_CiTmsGroupRowStatus_Type = RowStatus
_CiTmsGroupRowStatus_Object = MibTableColumn
ciTmsGroupRowStatus = _CiTmsGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 2, 1, 1, 7),
    _CiTmsGroupRowStatus_Type()
)
ciTmsGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciTmsGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsGroupRowStatus.setDescription("The status of this conceptual row. An entry can be created/deleted using this object. A row may be deleted by setting the RowStatus to 'destroy'.")
_CiTmsConsumerThreat_ObjectIdentity = ObjectIdentity
ciTmsConsumerThreat = _CiTmsConsumerThreat_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3)
)
_CiTmsThreatTable_Object = MibTable
ciTmsThreatTable = _CiTmsThreatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciTmsThreatTable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatTable.setDescription("This table represents the information about the threats the consumer has received from various controllers belonging to different TIDP groups it is registered with. A threat received from one controller in a TIDP group is uniquely identified by the threat id and owner id. A row is added to the table when a threat notification message is received by the consumer from the controller in a TIDP group. A row is deleted from the table when the consumer deletes the information about a threat received from a controller in a TIDP group.")
_CiTmsThreatEntry_Object = MibTableRow
ciTmsThreatEntry = _CiTmsThreatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1)
)
ciTmsThreatEntry.setIndexNames(
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatOwner"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIpType"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIp"),
)
if mibBuilder.loadTexts:
    ciTmsThreatEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatEntry.setDescription("Each entry represents a conceptual row in ciTmsThreatTable and corresponds to the information about a threat and it's various attributes, received from a controller in a given TIDP group.")


class _CiTmsThreatOwner_Type(Unsigned32):
    """Custom type ciTmsThreatOwner based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiTmsThreatOwner_Type.__name__ = "Unsigned32"
_CiTmsThreatOwner_Object = MibTableColumn
ciTmsThreatOwner = _CiTmsThreatOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 1),
    _CiTmsThreatOwner_Type()
)
ciTmsThreatOwner.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsThreatOwner.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatOwner.setDescription("This object identifies the controller that has notified the consumer about the threat.")


class _CiTmsThreatId_Type(Unsigned32):
    """Custom type ciTmsThreatId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsThreatId_Type.__name__ = "Unsigned32"
_CiTmsThreatId_Object = MibTableColumn
ciTmsThreatId = _CiTmsThreatId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 2),
    _CiTmsThreatId_Type()
)
ciTmsThreatId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsThreatId.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatId.setDescription("This object represents the identifier for the particular threat.")


class _CiTmsThreatVer_Type(Unsigned32):
    """Custom type ciTmsThreatVer based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiTmsThreatVer_Type.__name__ = "Unsigned32"
_CiTmsThreatVer_Object = MibTableColumn
ciTmsThreatVer = _CiTmsThreatVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 3),
    _CiTmsThreatVer_Type()
)
ciTmsThreatVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatVer.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatVer.setDescription("This object represents the version of the threat.")
_CiTmsThreatStatus_Type = CTmsThreatStatus
_CiTmsThreatStatus_Object = MibTableColumn
ciTmsThreatStatus = _CiTmsThreatStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 4),
    _CiTmsThreatStatus_Type()
)
ciTmsThreatStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatStatus.setDescription("This object represents the current status of the threat on the consumer. This is evaluated locally on consumer.")
_CiTmsThreatClass_Type = SnmpAdminString
_CiTmsThreatClass_Object = MibTableColumn
ciTmsThreatClass = _CiTmsThreatClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 5),
    _CiTmsThreatClass_Type()
)
ciTmsThreatClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatClass.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatClass.setDescription("This object represents the class of threat. An example of class is 'Worm'.")
_CiTmsThreatName_Type = SnmpAdminString
_CiTmsThreatName_Object = MibTableColumn
ciTmsThreatName = _CiTmsThreatName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 6),
    _CiTmsThreatName_Type()
)
ciTmsThreatName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatName.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatName.setDescription("This object represents name of the threat. An example of threat name is 'WittyWorm'.")
_CiTmsThreatActiveTimeDuration_Type = DateAndTime
_CiTmsThreatActiveTimeDuration_Object = MibTableColumn
ciTmsThreatActiveTimeDuration = _CiTmsThreatActiveTimeDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 7),
    _CiTmsThreatActiveTimeDuration_Type()
)
ciTmsThreatActiveTimeDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatActiveTimeDuration.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActiveTimeDuration.setDescription("This object represents the duration the threat has been active for.")


class _CiTmsThreatPriority_Type(Unsigned32):
    """Custom type ciTmsThreatPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CiTmsThreatPriority_Type.__name__ = "Unsigned32"
_CiTmsThreatPriority_Object = MibTableColumn
ciTmsThreatPriority = _CiTmsThreatPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 8),
    _CiTmsThreatPriority_Type()
)
ciTmsThreatPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatPriority.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatPriority.setDescription("This object represents the priority at which the consumer responds to this threat. A higher value indicates a lower priority for the threat and vice versa.")
_CiTmsThreatTcdf_Type = SnmpAdminString
_CiTmsThreatTcdf_Object = MibTableColumn
ciTmsThreatTcdf = _CiTmsThreatTcdf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 1, 1, 9),
    _CiTmsThreatTcdf_Type()
)
ciTmsThreatTcdf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatTcdf.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatTcdf.setDescription("This object represents the TCDF related information received in the threat. For example, <tcdf> <match> <eq field='ip.dst_addr' value='10.10.10.1'> </eq> </match> </tcdf>.")
_CiTmsThreatActionTable_Object = MibTable
ciTmsThreatActionTable = _CiTmsThreatActionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ciTmsThreatActionTable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionTable.setDescription("This table represents mitigation action for the respective threat. A threat is uniquely represented by the threat id, owner id, controller IP and TIDP group ID and hence corresponding objects are used as indices. A row is added to the table when the consumer enforces a mitigation action as a result of receiving a threat message from a controller in a TIDP group. A row is deleted from the table when the consumer removes the mitigation action taken for the threat received from a controller in a TIDP group.")
_CiTmsThreatActionEntry_Object = MibTableRow
ciTmsThreatActionEntry = _CiTmsThreatActionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1)
)
ciTmsThreatActionEntry.setIndexNames(
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatOwner"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIpType"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIp"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatAction"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamId"),
)
if mibBuilder.loadTexts:
    ciTmsThreatActionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionEntry.setDescription("Each entry represents a conceptual row in ciTmsThreatActionTable and corresponds to the information about the mitigation action applied for a particular threat.")
_CiTmsThreatAction_Type = CTmsActionType
_CiTmsThreatAction_Object = MibTableColumn
ciTmsThreatAction = _CiTmsThreatAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 1),
    _CiTmsThreatAction_Type()
)
ciTmsThreatAction.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsThreatAction.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatAction.setDescription("This object represents the mitigation action taken by the consumer for a threat.")
_CiTmsThreatActionParamId_Type = CTmsActionParamIdType
_CiTmsThreatActionParamId_Object = MibTableColumn
ciTmsThreatActionParamId = _CiTmsThreatActionParamId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 2),
    _CiTmsThreatActionParamId_Type()
)
ciTmsThreatActionParamId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamId.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamId.setDescription("This object identifies an action parameter.")
_CiTmsThreatActionParamType_Type = CTmsActionParamType
_CiTmsThreatActionParamType_Object = MibTableColumn
ciTmsThreatActionParamType = _CiTmsThreatActionParamType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 3),
    _CiTmsThreatActionParamType_Type()
)
ciTmsThreatActionParamType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamType.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamType.setDescription("This object represents the type of an action parameter.")


class _CiTmsThreatActionParamLength_Type(Unsigned32):
    """Custom type ciTmsThreatActionParamLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiTmsThreatActionParamLength_Type.__name__ = "Unsigned32"
_CiTmsThreatActionParamLength_Object = MibTableColumn
ciTmsThreatActionParamLength = _CiTmsThreatActionParamLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 4),
    _CiTmsThreatActionParamLength_Type()
)
ciTmsThreatActionParamLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamLength.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamLength.setDescription("This object represents the length of the action parameter identified by ciTmsThreatActionParamId.")
_CiTmsThreatActionParamValue_Type = SnmpAdminString
_CiTmsThreatActionParamValue_Object = MibTableColumn
ciTmsThreatActionParamValue = _CiTmsThreatActionParamValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 5),
    _CiTmsThreatActionParamValue_Type()
)
ciTmsThreatActionParamValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamValue.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionParamValue.setDescription("This object represents the value of the parameter identified by ciTmsThreatActionParamId. This value should be interpreted using type and length of the parameter value represented by ciTmsThreatActionParamType and ciTmsThreatActionParamLength respectively. In case of ciTmsThreatActionParamType being 'networkAddress', the first octet of this object will indicate the type of network address, i.e. it will be set to one of InetAddressType values as appropriate. The subsequent octets will carry the network address. For example, the first octet of ciTmsThreatActionParamValue will carry the value ipv4(1) and the next four octets will carry the respective octets of the IP address.")
_CiTmsThreatActionFailReason_Type = SnmpAdminString
_CiTmsThreatActionFailReason_Object = MibTableColumn
ciTmsThreatActionFailReason = _CiTmsThreatActionFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 2, 1, 6),
    _CiTmsThreatActionFailReason_Type()
)
ciTmsThreatActionFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciTmsThreatActionFailReason.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatActionFailReason.setDescription("This object specifies the reason for the failure of a particular threat mitigation action. 'OER mitigation not supported' is an example of the value populated for this object. For successfully mitigated threats, this will be a zero-length string.")
_CiTmsThreatInterfaceTable_Object = MibTable
ciTmsThreatInterfaceTable = _CiTmsThreatInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ciTmsThreatInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatInterfaceTable.setDescription("The application of threat mitigation is typically done on one or more interfaces. This table represents the status of mitigation action applied on the respective interfaces. A row is added to the table when the consumer enforces a mitigation action on a interface as a result of receiving a threat message from a controller in a TIDP group. A row is deleted from the table when the consumer removes a mitigation action taken on a interface as a result of threat received from a controller in a TIDP group.")
_CiTmsThreatInterfaceEntry_Object = MibTableRow
ciTmsThreatInterfaceEntry = _CiTmsThreatInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 3, 1)
)
ciTmsThreatInterfaceEntry.setIndexNames(
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatOwner"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupId"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIpType"),
    (0, "CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsControllerIp"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciTmsThreatInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsThreatInterfaceEntry.setDescription("Each entry represents a row in ciTmsThreatInterfaceTable and corresponds to the information about the interface on which the threat mitigation action is applied.")
_CiThreatInterfaceMitigationApplied_Type = TruthValue
_CiThreatInterfaceMitigationApplied_Object = MibTableColumn
ciThreatInterfaceMitigationApplied = _CiThreatInterfaceMitigationApplied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 3, 3, 1, 1),
    _CiThreatInterfaceMitigationApplied_Type()
)
ciThreatInterfaceMitigationApplied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciThreatInterfaceMitigationApplied.setStatus("current")
if mibBuilder.loadTexts:
    ciThreatInterfaceMitigationApplied.setDescription("This object indicates whether the mitigation action for a particular threat has been successfully applied on an interface or not. A value of 'true' indicates the successful application of mitigation action, while a value of 'false' indicates that the mitigation action couldn't be successfully applied on the interface. ")
_CiTiTmsConsumerNotifs_ObjectIdentity = ObjectIdentity
ciTiTmsConsumerNotifs = _CiTiTmsConsumerNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 4)
)


class _CiTmsConsStateChangeNotifEnable_Type(TruthValue):
    """Custom type ciTmsConsStateChangeNotifEnable based on TruthValue"""
    defaultValue = 2


_CiTmsConsStateChangeNotifEnable_Type.__name__ = "TruthValue"
_CiTmsConsStateChangeNotifEnable_Object = MibScalar
ciTmsConsStateChangeNotifEnable = _CiTmsConsStateChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 1, 4, 1),
    _CiTmsConsStateChangeNotifEnable_Type()
)
ciTmsConsStateChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciTmsConsStateChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciTmsConsStateChangeNotifEnable.setDescription("This object is used to control the generation of the ciscoTmsConsStateChange notifications. A value of 'true' indicates that the agent is enabled to generate this notification. A value of 'false' indicates the generation of this notification is currently disabled.")
_CiscoTmsMIBConform_ObjectIdentity = ObjectIdentity
ciscoTmsMIBConform = _CiscoTmsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2)
)
_CiscoTmsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTmsMIBCompliances = _CiscoTmsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 1)
)
_CiscoTmsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTmsMIBGroups = _CiscoTmsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2)
)

# Managed Objects groups

ciscoTmsConsumerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2, 1)
)
ciscoTmsConsumerGroup.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsConsumerDeviceId"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupsMaxEntries"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatsMaxEntries"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionMaxEntries"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsInterfaceMaxEntries"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsConsumerState"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsConsStateChangeNotifEnable"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupConsumerRegStatus"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupNotifEnable"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupStorageType"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTmsConsumerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTmsConsumerGroup.setDescription("This collection of objects represent the information about the TIDP groups, the controller(s) in a TIDP group and the status of a consumer's registration with the controller in the TIDP group.")

ciscoTmsThreatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2, 2)
)
ciscoTmsThreatGroup.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsActiveThreats"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsInActiveThreats"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatVer"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatStatus"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatClass"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatName"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActiveTimeDuration"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatPriority"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatTcdf"))
)
if mibBuilder.loadTexts:
    ciscoTmsThreatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTmsThreatGroup.setDescription("This collection of objects represents the information about the threats detected, as being targeted towards a consumer, by a controller in a TIDP group.")

ciscoTmsThreatActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2, 3)
)
ciscoTmsThreatActionGroup.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamType"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamLength"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamValue"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionFailReason"))
)
if mibBuilder.loadTexts:
    ciscoTmsThreatActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTmsThreatActionGroup.setDescription("This collection of objects represent the information about the mitigation actions taken for the respective threats by the consumer.")

ciscoTmsThreatInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2, 4)
)
ciscoTmsThreatInterfaceGroup.setObjects(
    ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciThreatInterfaceMitigationApplied")
)
if mibBuilder.loadTexts:
    ciscoTmsThreatInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTmsThreatInterfaceGroup.setDescription("This collection of objects represent the information about the interfaces on which the mitigation action for a particular threat is applied.")


# Notification objects

ciscoTmsConsStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 0, 1)
)
ciscoTmsConsStateChange.setObjects(
    ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsConsumerState")
)
if mibBuilder.loadTexts:
    ciscoTmsConsStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsConsStateChange.setDescription("This notification is generated to indicate the current operational state of the consumer, when the consumer undergoes a state change.")

ciscoTmsControllerUnreachable = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 0, 2)
)
ciscoTmsControllerUnreachable.setObjects(
    ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsGroupConsumerRegStatus")
)
if mibBuilder.loadTexts:
    ciscoTmsControllerUnreachable.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsControllerUnreachable.setDescription("This notification is generated by the consumer when the controller it has registered with becomes unreachable. This notification will be generated only when notification generation is enabled for the corresponding TIDP group through ciTmsGroupNotifEnable.")

ciscoTmsThreatStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 0, 3)
)
ciscoTmsThreatStatusChange.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatVer"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatStatus"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatPriority"))
)
if mibBuilder.loadTexts:
    ciscoTmsThreatStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsThreatStatusChange.setDescription("This notification is generated by the consumer when consumer acts upon a particular threat and changes the state of the threat. This notification will be generated only when notification generation is enabled for the corresponding TIDP group through ciTmsGroupNotifEnable.")

ciscoTmsMitigationActionFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 0, 4)
)
ciscoTmsMitigationActionFailed.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamType"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamLength"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionParamValue"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciTmsThreatActionFailReason"))
)
if mibBuilder.loadTexts:
    ciscoTmsMitigationActionFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsMitigationActionFailed.setDescription("This notification is generated by the consumer when the mitigation action enforced for a particular threat fails. The notification contains the information about the failed mitigation action and the reason for the failure indicated by ciTmsThreatActionFailReason. This notification will be generated only when notification generation is enabled for the corresponding TIDP group through ciTmsGroupNotifEnable.")


# Notifications groups

ciscoTmsNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 2, 5)
)
ciscoTmsNotificationGroup.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsConsStateChange"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsControllerUnreachable"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsThreatStatusChange"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsMitigationActionFailed"))
)
if mibBuilder.loadTexts:
    ciscoTmsNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsNotificationGroup.setDescription("This collection of objects represent the notifications generated by the consumer.")


# Agent capabilities


# Module compliance

ciscoTmsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 603, 2, 1, 1)
)
ciscoTmsMIBCompliance.setObjects(
      *(("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsConsumerGroup"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsThreatGroup"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsThreatActionGroup"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsThreatInterfaceGroup"),
        ("CISCO-THREAT-MITIGATION-SERVICE-MIB", "ciscoTmsNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoTmsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTmsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoThreatMitigationServiceMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-THREAT-MITIGATION-SERVICE-MIB",
    **{"CTmsConsumerState": CTmsConsumerState,
       "CTmsConsumerRegistrationStatus": CTmsConsumerRegistrationStatus,
       "CTmsThreatStatus": CTmsThreatStatus,
       "CTmsActionType": CTmsActionType,
       "CTmsActionParamIdType": CTmsActionParamIdType,
       "CTmsActionParamType": CTmsActionParamType,
       "ciscoThreatMitigationServiceMIB": ciscoThreatMitigationServiceMIB,
       "ciscoTmsMIBNotifs": ciscoTmsMIBNotifs,
       "ciscoTmsConsStateChange": ciscoTmsConsStateChange,
       "ciscoTmsControllerUnreachable": ciscoTmsControllerUnreachable,
       "ciscoTmsThreatStatusChange": ciscoTmsThreatStatusChange,
       "ciscoTmsMitigationActionFailed": ciscoTmsMitigationActionFailed,
       "ciscoTmsMIBObjects": ciscoTmsMIBObjects,
       "ciTmsConsumerGlobals": ciTmsConsumerGlobals,
       "ciTmsActiveThreats": ciTmsActiveThreats,
       "ciTmsInActiveThreats": ciTmsInActiveThreats,
       "ciTmsConsumerDeviceId": ciTmsConsumerDeviceId,
       "ciTmsGroupsMaxEntries": ciTmsGroupsMaxEntries,
       "ciTmsThreatsMaxEntries": ciTmsThreatsMaxEntries,
       "ciTmsThreatActionMaxEntries": ciTmsThreatActionMaxEntries,
       "ciTmsInterfaceMaxEntries": ciTmsInterfaceMaxEntries,
       "ciTmsConsumerState": ciTmsConsumerState,
       "ciTmsConsumerGroup": ciTmsConsumerGroup,
       "ciTmsGroupTable": ciTmsGroupTable,
       "ciTmsGroupEntry": ciTmsGroupEntry,
       "ciTmsGroupId": ciTmsGroupId,
       "ciTmsControllerIpType": ciTmsControllerIpType,
       "ciTmsControllerIp": ciTmsControllerIp,
       "ciTmsGroupConsumerRegStatus": ciTmsGroupConsumerRegStatus,
       "ciTmsGroupNotifEnable": ciTmsGroupNotifEnable,
       "ciTmsGroupStorageType": ciTmsGroupStorageType,
       "ciTmsGroupRowStatus": ciTmsGroupRowStatus,
       "ciTmsConsumerThreat": ciTmsConsumerThreat,
       "ciTmsThreatTable": ciTmsThreatTable,
       "ciTmsThreatEntry": ciTmsThreatEntry,
       "ciTmsThreatOwner": ciTmsThreatOwner,
       "ciTmsThreatId": ciTmsThreatId,
       "ciTmsThreatVer": ciTmsThreatVer,
       "ciTmsThreatStatus": ciTmsThreatStatus,
       "ciTmsThreatClass": ciTmsThreatClass,
       "ciTmsThreatName": ciTmsThreatName,
       "ciTmsThreatActiveTimeDuration": ciTmsThreatActiveTimeDuration,
       "ciTmsThreatPriority": ciTmsThreatPriority,
       "ciTmsThreatTcdf": ciTmsThreatTcdf,
       "ciTmsThreatActionTable": ciTmsThreatActionTable,
       "ciTmsThreatActionEntry": ciTmsThreatActionEntry,
       "ciTmsThreatAction": ciTmsThreatAction,
       "ciTmsThreatActionParamId": ciTmsThreatActionParamId,
       "ciTmsThreatActionParamType": ciTmsThreatActionParamType,
       "ciTmsThreatActionParamLength": ciTmsThreatActionParamLength,
       "ciTmsThreatActionParamValue": ciTmsThreatActionParamValue,
       "ciTmsThreatActionFailReason": ciTmsThreatActionFailReason,
       "ciTmsThreatInterfaceTable": ciTmsThreatInterfaceTable,
       "ciTmsThreatInterfaceEntry": ciTmsThreatInterfaceEntry,
       "ciThreatInterfaceMitigationApplied": ciThreatInterfaceMitigationApplied,
       "ciTiTmsConsumerNotifs": ciTiTmsConsumerNotifs,
       "ciTmsConsStateChangeNotifEnable": ciTmsConsStateChangeNotifEnable,
       "ciscoTmsMIBConform": ciscoTmsMIBConform,
       "ciscoTmsMIBCompliances": ciscoTmsMIBCompliances,
       "ciscoTmsMIBCompliance": ciscoTmsMIBCompliance,
       "ciscoTmsMIBGroups": ciscoTmsMIBGroups,
       "ciscoTmsConsumerGroup": ciscoTmsConsumerGroup,
       "ciscoTmsThreatGroup": ciscoTmsThreatGroup,
       "ciscoTmsThreatActionGroup": ciscoTmsThreatActionGroup,
       "ciscoTmsThreatInterfaceGroup": ciscoTmsThreatInterfaceGroup,
       "ciscoTmsNotificationGroup": ciscoTmsNotificationGroup}
)
