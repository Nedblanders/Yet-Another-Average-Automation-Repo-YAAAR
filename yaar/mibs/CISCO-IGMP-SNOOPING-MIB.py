# SNMP MIB module (CISCO-IGMP-SNOOPING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IGMP-SNOOPING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:18 2026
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

(VlanIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-PRIVATE-VLAN-MIB",
    "VlanIndexOrZero")

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoPortList,
 CiscoPortListRange) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPortList",
    "CiscoPortListRange")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIgmpSnoopingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263)
)
if mibBuilder.loadTexts:
    ciscoIgmpSnoopingMIB.setRevisions(
        ("2010-06-08 00:00",
         "2007-11-08 00:00",
         "2004-04-02 00:00",
         "2003-03-24 00:00",
         "2002-05-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIgmpSnoopingMIB.setLastUpdated("201006080000Z")
if mibBuilder.loadTexts:
    ciscoIgmpSnoopingMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoIgmpSnoopingMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-ipmulticast@cisco.com")
if mibBuilder.loadTexts:
    ciscoIgmpSnoopingMIB.setDescription("The MIB module for IGMP Snooping feature. Internet Group Management Protocol (IGMP) is the protocol used by IPv4 end hosts to indicate their interest in receiving multicast traffic for certain multicast groups to neighboring multicast routers. Version 3 of IGMP adds support for source based filtering; which means the end hosts can specifically indicate to receive or not-receive multicast packets from specific source addresses. This information is used by the multicast routers to restrict forwarding of multicast traffic for the host. IGMP Snooping is a switch protocol. A switch that implements IGMP Snooping listens to the IGMP messages exchanged between the hosts and router, then provides selective transmission of multicast traffic based on multicast mac destination address or multicast group address. With IGMPv3 support, IGMP Snooping can potentially provide selective transmission of multicast data based on (source address, group address) onto the ports that are interested. In addition to this, IGMP Snooping can also provide proxy reporting, report suppression and fast leave capabilities.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CisIgmpMode(TextualConvention, Integer32):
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
        *(("auto", 1),
          ("igmpOnly", 2),
          ("igmpCgmp", 3))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents a working mode of IGMP protocol in a device. auto(1) : The system decides the working mode by itself. igmpOnly(2): Working on IGMP mode only. igmpCgmp(3): Working on both IGMP and CGMP modes."


class CisIgmpVersion(TextualConvention, Integer32):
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
        *(("version1", 1),
          ("version2", 2),
          ("version3", 3),
          ("unknown", 4))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents the version of IGMP: version1(1) : Version 1 of IGMP version2(2) : Version 2 of IGMP version3(3) : Version 3 of IGMP unknown(4) : Version of IGMP is not determined."


# MIB Managed Objects in the order of their OIDs

_CiscoIgmpSnoopingNotification_ObjectIdentity = ObjectIdentity
ciscoIgmpSnoopingNotification = _CiscoIgmpSnoopingNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 0)
)
_CiscoIgmpSnoopingMIBObject_ObjectIdentity = ObjectIdentity
ciscoIgmpSnoopingMIBObject = _CiscoIgmpSnoopingMIBObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1)
)
_CisSystemInfo_ObjectIdentity = ObjectIdentity
cisSystemInfo = _CisSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1)
)
_CisIgmpSnoopingEnabled_Type = TruthValue
_CisIgmpSnoopingEnabled_Object = MibScalar
cisIgmpSnoopingEnabled = _CisIgmpSnoopingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 1),
    _CisIgmpSnoopingEnabled_Type()
)
cisIgmpSnoopingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpSnoopingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpSnoopingEnabled.setDescription("This object indicates whether IGMP Snooping has been enabled for the system.")
_CisV3ProcessEnabledAdminStatus_Type = TruthValue
_CisV3ProcessEnabledAdminStatus_Object = MibScalar
cisV3ProcessEnabledAdminStatus = _CisV3ProcessEnabledAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 2),
    _CisV3ProcessEnabledAdminStatus_Type()
)
cisV3ProcessEnabledAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisV3ProcessEnabledAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisV3ProcessEnabledAdminStatus.setDescription("This object indicates the administrative status of IGMP v3 processing in the system. With the condition that IGMP protocol has been enabled, a system will process IGMPv3 messages if this object is set to 'true', or it will process only IGMPv1/v2 messages if this object is set to 'false'.")
_CisV3ProcessEnabledOperStatus_Type = TruthValue
_CisV3ProcessEnabledOperStatus_Object = MibScalar
cisV3ProcessEnabledOperStatus = _CisV3ProcessEnabledOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 3),
    _CisV3ProcessEnabledOperStatus_Type()
)
cisV3ProcessEnabledOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3ProcessEnabledOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisV3ProcessEnabledOperStatus.setDescription("This object indicates the current operational status of IGMP v3 processing in the system. This object is enabled if the system is operating with IGMPv3 protocol. Value of this object will be set to 'true' if the system is operating in IGMP v3, and 'false' if it is operating in IGMPv1/v2.")
_CisFastLeaveEnabled_Type = TruthValue
_CisFastLeaveEnabled_Object = MibScalar
cisFastLeaveEnabled = _CisFastLeaveEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 4),
    _CisFastLeaveEnabled_Type()
)
cisFastLeaveEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisFastLeaveEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisFastLeaveEnabled.setDescription("This object indicates whether Fast-Leave mechanism has been configured to be enabled in the system. If Fast-Leave is enabled in the switch, IGMP Snooping will prune the port on which an IGMP leave message has been received without waiting for the Group Specific Query to timeout to determine whether there are any more hosts on that port for that group. If the value of cisV3ProcessEnabledOperStatus is 'false', this object will not have any effect.")
_CisFastBlockEnabled_Type = TruthValue
_CisFastBlockEnabled_Object = MibScalar
cisFastBlockEnabled = _CisFastBlockEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 5),
    _CisFastBlockEnabled_Type()
)
cisFastBlockEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisFastBlockEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisFastBlockEnabled.setDescription("The object indicates whether Fast-Block mechanism has been enabled for the system. This object only has effect if the value of cisV3ProcessEnabledOperStatus is 'true'.")
_CisAdminMode_Type = CisIgmpMode
_CisAdminMode_Object = MibScalar
cisAdminMode = _CisAdminMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 6),
    _CisAdminMode_Type()
)
cisAdminMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisAdminMode.setStatus("current")
if mibBuilder.loadTexts:
    cisAdminMode.setDescription("The object indicates the administrative snooping mode of IGMP Snooping feature, depends on whether only IGMP devices, or also CGMP devices are existing in the network.")
_CisOperMode_Type = CisIgmpMode
_CisOperMode_Object = MibScalar
cisOperMode = _CisOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 7),
    _CisOperMode_Type()
)
cisOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cisOperMode.setDescription("The object indicates the operational snooping mode of the device. The object should return igmpOnly(2) or igmpCgmp(3) only. Value of this object is meaningful only if the value of cisIgmpSnoopingEnabled is 'true'.")


class _CisLeaveQueryType_Type(Integer32):
    """Custom type cisLeaveQueryType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("generalQuery", 1),
          ("macGenQuery", 2),
          ("auto", 3))
    )


_CisLeaveQueryType_Type.__name__ = "Integer32"
_CisLeaveQueryType_Object = MibScalar
cisLeaveQueryType = _CisLeaveQueryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 8),
    _CisLeaveQueryType_Type()
)
cisLeaveQueryType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisLeaveQueryType.setStatus("current")
if mibBuilder.loadTexts:
    cisLeaveQueryType.setDescription("The object indicates the type of IGMP-leave query that the device will send on the interface the IGMP-leave message was received. generalQuery(1) : A General Query will be sent to all hosts connecting to that interface. macGenQuery(2) : A MAC-Based General Query will be sent to all hosts in multicast groups that are associated with the MAC-level address. MAC-Based General Query is not a standard, it is a part of CGMP (Cisco Group Management Protocol). auto(3) : A Group-Specific query will be sent if there are no IGMPv1 hosts detected in the network. Otherwise a MAC-Based General Query will be sent.")


class _CisAddressAliasingMode_Type(Integer32):
    """Custom type cisAddressAliasingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("fallback", 2))
    )


_CisAddressAliasingMode_Type.__name__ = "Integer32"
_CisAddressAliasingMode_Object = MibScalar
cisAddressAliasingMode = _CisAddressAliasingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 9),
    _CisAddressAliasingMode_Type()
)
cisAddressAliasingMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisAddressAliasingMode.setStatus("current")
if mibBuilder.loadTexts:
    cisAddressAliasingMode.setDescription("The object indicates the current IGMP Address Aliasing Mode of the device. normal(1) : IGMP is working in normal mode without detecting address aliasing. fallback(2): address aliasing is detected. The device stops listening to the multicast control traffic and stays in the fallback mode for an expiry time before getting back to the normal mode.")
_CisFallbackTime_Type = TimeStamp
_CisFallbackTime_Object = MibScalar
cisFallbackTime = _CisFallbackTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 10),
    _CisFallbackTime_Type()
)
cisFallbackTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisFallbackTime.setStatus("current")
if mibBuilder.loadTexts:
    cisFallbackTime.setDescription("The object indicates the time the IGMP address aliasing mode is fallback(2).")
_CisReportSuppressionEnabled_Type = TruthValue
_CisReportSuppressionEnabled_Object = MibScalar
cisReportSuppressionEnabled = _CisReportSuppressionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 11),
    _CisReportSuppressionEnabled_Type()
)
cisReportSuppressionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisReportSuppressionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisReportSuppressionEnabled.setDescription("When this object is set to 'true', IGMP Snooping will suppress duplicate IGMP Reports. When this object is set to 'false', all IGMP Reports are forwarded to all multicast routers in the VLAN.")


class _CisTopoChangeFloodQueryCount_Type(Unsigned32):
    """Custom type cisTopoChangeFloodQueryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CisTopoChangeFloodQueryCount_Type.__name__ = "Unsigned32"
_CisTopoChangeFloodQueryCount_Object = MibScalar
cisTopoChangeFloodQueryCount = _CisTopoChangeFloodQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 12),
    _CisTopoChangeFloodQueryCount_Type()
)
cisTopoChangeFloodQueryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisTopoChangeFloodQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cisTopoChangeFloodQueryCount.setDescription("This object specifies the flooding period for multicast traffic upon receiving Topology Change Notifications (TCN). IGMP Snooping will flood multicast traffic until cisTopoChangeFloodQueryCount number of IGMP General Queries are received by IGMP Snooping.")
_CisTopoChangeQuerySolicitEnabled_Type = TruthValue
_CisTopoChangeQuerySolicitEnabled_Object = MibScalar
cisTopoChangeQuerySolicitEnabled = _CisTopoChangeQuerySolicitEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 13),
    _CisTopoChangeQuerySolicitEnabled_Type()
)
cisTopoChangeQuerySolicitEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisTopoChangeQuerySolicitEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisTopoChangeQuerySolicitEnabled.setDescription("This object specifies whether the device running IGMP Snooping will solicit IGMP General Queries from the Querier upon receiving a Topology Change Notification (TCN). The root device will always solicit IGMP General Queries on TCN irrespective of the value of cisTopoChangeQuerySolicitEnabled.")
_CisSourceOnlyLearningEnabled_Type = TruthValue
_CisSourceOnlyLearningEnabled_Object = MibScalar
cisSourceOnlyLearningEnabled = _CisSourceOnlyLearningEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 14),
    _CisSourceOnlyLearningEnabled_Type()
)
cisSourceOnlyLearningEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisSourceOnlyLearningEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyLearningEnabled.setDescription("This object specifies whether Source Only multicast entries are learned by IGMP Snooping or not.")


class _CisSourceOnlyEntryAgeTime_Type(Integer32):
    """Custom type cisSourceOnlyEntryAgeTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2880),
    )


_CisSourceOnlyEntryAgeTime_Type.__name__ = "Integer32"
_CisSourceOnlyEntryAgeTime_Object = MibScalar
cisSourceOnlyEntryAgeTime = _CisSourceOnlyEntryAgeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 15),
    _CisSourceOnlyEntryAgeTime_Type()
)
cisSourceOnlyEntryAgeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgeTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgeTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgeTime.setDescription("This object specifies the aging time for Source Only multicast entries when cisSourceOnlyLearningEnabled is set to 'true'. When cisSourceOnlyEntryAgeTime is set to 0, aging is disabled. This object is deprecated and replaced by 'cisSourceOnlyEntryAgingTime'.")


class _CisV3SnoopingSupport_Type(Integer32):
    """Custom type cisV3SnoopingSupport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("basic", 1),
          ("full", 2))
    )


_CisV3SnoopingSupport_Type.__name__ = "Integer32"
_CisV3SnoopingSupport_Object = MibScalar
cisV3SnoopingSupport = _CisV3SnoopingSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 16),
    _CisV3SnoopingSupport_Type()
)
cisV3SnoopingSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3SnoopingSupport.setStatus("current")
if mibBuilder.loadTexts:
    cisV3SnoopingSupport.setDescription("This object indicates IGMP Snooping support for IGMPv3 as described below: basic(1): Basic support for IGMPv3. IGMPv3 packets are processed similar to IGMPv2 packets. In other words Source list information is not used. Although this does not break multicast traffic to IGMPv3 hosts, it does not provide any other benefits such as Fast Leave for IGMPv3 hosts, Explicit Host Tracking and Source based filtering. full(2): Full support for IGMPv3. Provides full IGMPv3 Snooping support. This includes processing of IGMPv3 source list information along with group information. Provides support for features such as Fast Leave, Explicit Host Tracking and Proxy Reporting and a potential to do Source based filtering. The value of this object is valid only when cisV3ProcessEnabledAdminStatus is set to 'true'.")
_CisSourceOnlyEntryAgingTime_Type = Unsigned32
_CisSourceOnlyEntryAgingTime_Object = MibScalar
cisSourceOnlyEntryAgingTime = _CisSourceOnlyEntryAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 17),
    _CisSourceOnlyEntryAgingTime_Type()
)
cisSourceOnlyEntryAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cisSourceOnlyEntryAgingTime.setDescription("This object specifies the aging time in seconds for Source Only multicast entries when cisSourceOnlyLearningEnabled is set to 'true'. When cisSourceOnlyEntryAgingTime is set to 0, aging is disabled.")


class _CisRobustnessVariable_Type(Unsigned32):
    """Custom type cisRobustnessVariable based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 7),
    )


_CisRobustnessVariable_Type.__name__ = "Unsigned32"
_CisRobustnessVariable_Object = MibScalar
cisRobustnessVariable = _CisRobustnessVariable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 18),
    _CisRobustnessVariable_Type()
)
cisRobustnessVariable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisRobustnessVariable.setStatus("current")
if mibBuilder.loadTexts:
    cisRobustnessVariable.setReference("RFC 3376, 8.1")
if mibBuilder.loadTexts:
    cisRobustnessVariable.setDescription("Specifies the Robustness Variable of this device. This value will be used at each VLAN if the corresponding instance of cisVlanRobustnessVariable is not configured.")


class _CisLastMemberQueryInterval_Type(Unsigned32):
    """Custom type cisLastMemberQueryInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CisLastMemberQueryInterval_Type.__name__ = "Unsigned32"
_CisLastMemberQueryInterval_Object = MibScalar
cisLastMemberQueryInterval = _CisLastMemberQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 19),
    _CisLastMemberQueryInterval_Type()
)
cisLastMemberQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisLastMemberQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisLastMemberQueryInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cisLastMemberQueryInterval.setReference("RFC 3376, 8.8")
if mibBuilder.loadTexts:
    cisLastMemberQueryInterval.setDescription("Specifies the IGMP Last Member Query Interval of this device. This value will be used at each VLAN if the corresponding instance of cisVlanLeaveQueryInterval is not configured.")


class _CisLastMemberQueryCount_Type(Unsigned32):
    """Custom type cisLastMemberQueryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CisLastMemberQueryCount_Type.__name__ = "Unsigned32"
_CisLastMemberQueryCount_Object = MibScalar
cisLastMemberQueryCount = _CisLastMemberQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 20),
    _CisLastMemberQueryCount_Type()
)
cisLastMemberQueryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisLastMemberQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cisLastMemberQueryCount.setDescription("Specifies the Last Member Query Count value of this device. This value will be used at each VLAN if the corresponding instance of cisVlanLastMemberQueryCount is not configured.")
_CisTimeToLiveCheckEnabled_Type = TruthValue
_CisTimeToLiveCheckEnabled_Object = MibScalar
cisTimeToLiveCheckEnabled = _CisTimeToLiveCheckEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 21),
    _CisTimeToLiveCheckEnabled_Type()
)
cisTimeToLiveCheckEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisTimeToLiveCheckEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisTimeToLiveCheckEnabled.setDescription("Specifies whether Time-To-Live (TTL) check is enabled when processing IGMP packets in the system. Setting this object to 'false' disables TTL check when processing IGMP packets in the system. Setting this object to 'true' enables TTL check, whether TTL check for IGMP packets on each VLAN is done or not is controlled by the corresponding instance of cisVlanTimeToLiveCheckEnabled.")
_CisRouterAlertCheckEnabled_Type = TruthValue
_CisRouterAlertCheckEnabled_Object = MibScalar
cisRouterAlertCheckEnabled = _CisRouterAlertCheckEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 1, 22),
    _CisRouterAlertCheckEnabled_Type()
)
cisRouterAlertCheckEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisRouterAlertCheckEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisRouterAlertCheckEnabled.setDescription("Specifies whether checking of Router-Alert option is enabled for IGMP traffic in the system. Setting this object to 'false' disables Router-Alert check in the system. Setting this object to 'true' enables Router-Alert check, whether Router-Alert check is performed at each VLAN is controlled by the corresponding instance of cisVlanRouterAlertCheckEnabled.")
_CisStatisticsInfo_ObjectIdentity = ObjectIdentity
cisStatisticsInfo = _CisStatisticsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2)
)
_CisInterfaceStatsTable_Object = MibTable
cisInterfaceStatsTable = _CisInterfaceStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cisInterfaceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cisInterfaceStatsTable.setDescription("Table contains statistics information for IGMP Snooping. An entry appears in this table for each IGMP Snooping capable interface in the device.")
_CisInterfaceStatsEntry_Object = MibTableRow
cisInterfaceStatsEntry = _CisInterfaceStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1)
)
cisInterfaceStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cisInterfaceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisInterfaceStatsEntry.setDescription("An entry contains statistics information for a specific IGMP Snooping capable interface. It provides information about IGMP messages and reports that have been transmitted and received at the interface.")
_CisTxGeneralQueries_Type = Counter32
_CisTxGeneralQueries_Object = MibTableColumn
cisTxGeneralQueries = _CisTxGeneralQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 1),
    _CisTxGeneralQueries_Type()
)
cisTxGeneralQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisTxGeneralQueries.setStatus("current")
if mibBuilder.loadTexts:
    cisTxGeneralQueries.setDescription("Total IGMP General Queries that have been transmitted through an interface.")
_CisTxGroupSpecificQueries_Type = Counter32
_CisTxGroupSpecificQueries_Object = MibTableColumn
cisTxGroupSpecificQueries = _CisTxGroupSpecificQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 2),
    _CisTxGroupSpecificQueries_Type()
)
cisTxGroupSpecificQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisTxGroupSpecificQueries.setStatus("current")
if mibBuilder.loadTexts:
    cisTxGroupSpecificQueries.setDescription("Total IGMP Group-Specific Queries that have been transmitted through an interface.")
_CisTxReports_Type = Counter32
_CisTxReports_Object = MibTableColumn
cisTxReports = _CisTxReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 3),
    _CisTxReports_Type()
)
cisTxReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisTxReports.setStatus("current")
if mibBuilder.loadTexts:
    cisTxReports.setDescription("Total IGMP Membership Reports that have been transmitted through an interface.")
_CisTxLeaves_Type = Counter32
_CisTxLeaves_Object = MibTableColumn
cisTxLeaves = _CisTxLeaves_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 4),
    _CisTxLeaves_Type()
)
cisTxLeaves.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisTxLeaves.setStatus("current")
if mibBuilder.loadTexts:
    cisTxLeaves.setDescription("Total IGMP Leave messages that have been transmitted through an interface.")
_CisRxGeneralQueries_Type = Counter32
_CisRxGeneralQueries_Object = MibTableColumn
cisRxGeneralQueries = _CisRxGeneralQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 5),
    _CisRxGeneralQueries_Type()
)
cisRxGeneralQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxGeneralQueries.setStatus("current")
if mibBuilder.loadTexts:
    cisRxGeneralQueries.setDescription("Total IGMP General Queries that have been received at an interface.")
_CisRxGroupSpecificQueries_Type = Counter32
_CisRxGroupSpecificQueries_Object = MibTableColumn
cisRxGroupSpecificQueries = _CisRxGroupSpecificQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 6),
    _CisRxGroupSpecificQueries_Type()
)
cisRxGroupSpecificQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxGroupSpecificQueries.setStatus("current")
if mibBuilder.loadTexts:
    cisRxGroupSpecificQueries.setDescription("Total IGMP Group-Specific Queries that have been received at an interface.")
_CisRxReports_Type = Counter32
_CisRxReports_Object = MibTableColumn
cisRxReports = _CisRxReports_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 7),
    _CisRxReports_Type()
)
cisRxReports.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxReports.setStatus("current")
if mibBuilder.loadTexts:
    cisRxReports.setDescription("Total IGMP Membership Reports that have been received at an interface.")
_CisRxLeaves_Type = Counter32
_CisRxLeaves_Object = MibTableColumn
cisRxLeaves = _CisRxLeaves_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 8),
    _CisRxLeaves_Type()
)
cisRxLeaves.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxLeaves.setStatus("current")
if mibBuilder.loadTexts:
    cisRxLeaves.setDescription("Total IGMP Leave messages that have been received at an interface.")
_CisRxValidPackets_Type = Counter32
_CisRxValidPackets_Object = MibTableColumn
cisRxValidPackets = _CisRxValidPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 9),
    _CisRxValidPackets_Type()
)
cisRxValidPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxValidPackets.setStatus("current")
if mibBuilder.loadTexts:
    cisRxValidPackets.setDescription("Total valid IGMP packets have been received at an interface.")
_CisRxInvalidPackets_Type = Counter32
_CisRxInvalidPackets_Object = MibTableColumn
cisRxInvalidPackets = _CisRxInvalidPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 10),
    _CisRxInvalidPackets_Type()
)
cisRxInvalidPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxInvalidPackets.setStatus("current")
if mibBuilder.loadTexts:
    cisRxInvalidPackets.setDescription("Total packets those are not valid IGMP messages received at an interface.")
_CisRxOtherPackets_Type = Counter32
_CisRxOtherPackets_Object = MibTableColumn
cisRxOtherPackets = _CisRxOtherPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 11),
    _CisRxOtherPackets_Type()
)
cisRxOtherPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxOtherPackets.setStatus("current")
if mibBuilder.loadTexts:
    cisRxOtherPackets.setDescription("Total non IGMP messages messages that have been received at an interface, comprising cgmp join, pim hello, dvmrp and mospf messages.")
_CisRxMACGeneralQueries_Type = Counter32
_CisRxMACGeneralQueries_Object = MibTableColumn
cisRxMACGeneralQueries = _CisRxMACGeneralQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 12),
    _CisRxMACGeneralQueries_Type()
)
cisRxMACGeneralQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxMACGeneralQueries.setStatus("current")
if mibBuilder.loadTexts:
    cisRxMACGeneralQueries.setDescription("Total MAC-based General Queries that have been received at an interface.")
_CisRxTopoNotifications_Type = Counter32
_CisRxTopoNotifications_Object = MibTableColumn
cisRxTopoNotifications = _CisRxTopoNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 13),
    _CisRxTopoNotifications_Type()
)
cisRxTopoNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisRxTopoNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cisRxTopoNotifications.setDescription("Total Topology Change Notifications that have been received at an interface.")
_CisV3Allows_Type = Counter32
_CisV3Allows_Object = MibTableColumn
cisV3Allows = _CisV3Allows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 14),
    _CisV3Allows_Type()
)
cisV3Allows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3Allows.setStatus("current")
if mibBuilder.loadTexts:
    cisV3Allows.setDescription("Number of Source-List-Change records with the record type ALLOW_NEW_SOURCES that have been sent from hosts connected to an interface. This record type indicates that the Source Address fields in this Group Record contain a list of additional sources that the system wishes to hear from, for packets sent to the specified multicast address.")
_CisV3Blocks_Type = Counter32
_CisV3Blocks_Object = MibTableColumn
cisV3Blocks = _CisV3Blocks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 15),
    _CisV3Blocks_Type()
)
cisV3Blocks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3Blocks.setStatus("current")
if mibBuilder.loadTexts:
    cisV3Blocks.setDescription("Number of Source-List-Change records with the record type BLOCK_OLD_SOURCE that have been sent from hosts connected to an interface. This record type indicates that the Source Address fields in this Group Record contain a list of the sources that the system no longer wishes to hear from, for packets sent to the specified multicast address.")
_CisV3IsIncluded_Type = Counter32
_CisV3IsIncluded_Object = MibTableColumn
cisV3IsIncluded = _CisV3IsIncluded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 16),
    _CisV3IsIncluded_Type()
)
cisV3IsIncluded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3IsIncluded.setStatus("current")
if mibBuilder.loadTexts:
    cisV3IsIncluded.setDescription("Number of Current-State records with the state MODE_IS_INCLUDE that have been sent from hosts in response to a Query received at an interface. This state indicates that the interface has a filter mode of INCLUDE for the specified multicast address.")
_CisV3IsExcluded_Type = Counter32
_CisV3IsExcluded_Object = MibTableColumn
cisV3IsExcluded = _CisV3IsExcluded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 17),
    _CisV3IsExcluded_Type()
)
cisV3IsExcluded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3IsExcluded.setStatus("current")
if mibBuilder.loadTexts:
    cisV3IsExcluded.setDescription("Number of Current-State records with the state MODE_IS_EXCLUDE that have been sent from hosts in response to a Query received at an interfaces. This state indicates that the interface has a filter mode of EXCLUDE for the specified multicast address.")
_CisV3ToIncluded_Type = Counter32
_CisV3ToIncluded_Object = MibTableColumn
cisV3ToIncluded = _CisV3ToIncluded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 18),
    _CisV3ToIncluded_Type()
)
cisV3ToIncluded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3ToIncluded.setStatus("current")
if mibBuilder.loadTexts:
    cisV3ToIncluded.setDescription("Number of Filter-Mode-Change records with the record type CHANGE_TO_INCLUDE_MODE that have been sent through an interface. This type of record indicates that the filter mode has been changed to INCLUDE mode for the specified multicast address, and the Source Address fields in this Group Record will contain the new source list for the specified multicast address, if it is not empty.")
_CisV3ToExcluded_Type = Counter32
_CisV3ToExcluded_Object = MibTableColumn
cisV3ToExcluded = _CisV3ToExcluded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 2, 1, 1, 19),
    _CisV3ToExcluded_Type()
)
cisV3ToExcluded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisV3ToExcluded.setStatus("current")
if mibBuilder.loadTexts:
    cisV3ToExcluded.setDescription("Number of Filter-Mode-Change records with the record type CHANGE_TO_EXCLUDE_MODE that have been sent through an interface. This type of record indicates that the filter mode has been changed to EXCLUDE mode for the specified multicast address, and the Source Address fields in this Group Record will contain the new source list for the specified multicast address, if it is not empty.")
_CisRateLimitInfo_ObjectIdentity = ObjectIdentity
cisRateLimitInfo = _CisRateLimitInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3)
)
_CisGeneralQueryRateLimit_Type = Unsigned32
_CisGeneralQueryRateLimit_Object = MibScalar
cisGeneralQueryRateLimit = _CisGeneralQueryRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 1),
    _CisGeneralQueryRateLimit_Type()
)
cisGeneralQueryRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisGeneralQueryRateLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisGeneralQueryRateLimit.setUnits("packets per 30 seconds")
if mibBuilder.loadTexts:
    cisGeneralQueryRateLimit.setDescription("Rate limit for General-Query packets per 30 seconds from a control plane address. If the packets exceed the rate, snooping will be stalled for a period of 30 seconds.")
_CisDvmrpRateLimit_Type = Unsigned32
_CisDvmrpRateLimit_Object = MibScalar
cisDvmrpRateLimit = _CisDvmrpRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 2),
    _CisDvmrpRateLimit_Type()
)
cisDvmrpRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisDvmrpRateLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisDvmrpRateLimit.setUnits("packets per 30 seconds")
if mibBuilder.loadTexts:
    cisDvmrpRateLimit.setDescription("Rate limit for DVMRP packets per 30 seconds from a control plane address. If the packets exceed the rate, snooping will be stalled for a period of 30 second.")
_CisMospf1RateLimit_Type = Unsigned32
_CisMospf1RateLimit_Object = MibScalar
cisMospf1RateLimit = _CisMospf1RateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 3),
    _CisMospf1RateLimit_Type()
)
cisMospf1RateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisMospf1RateLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMospf1RateLimit.setUnits("packets per 30 seconds")
if mibBuilder.loadTexts:
    cisMospf1RateLimit.setDescription("Rate limit for MOSPF1 packets per 30 seconds from a control plane address. If the packets exceed the rate, snooping will be stalled for a period of 30 second.")
_CisMospf2RateLimit_Type = Unsigned32
_CisMospf2RateLimit_Object = MibScalar
cisMospf2RateLimit = _CisMospf2RateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 4),
    _CisMospf2RateLimit_Type()
)
cisMospf2RateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisMospf2RateLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMospf2RateLimit.setUnits("packets per 30 seconds")
if mibBuilder.loadTexts:
    cisMospf2RateLimit.setDescription("Rate limit for MOSPF2 packets per 30 seconds from a control plane address. If the packets exceed the rate, snooping will be stalled for a period of 30 second.")
_CisPimV2RateLimit_Type = Unsigned32
_CisPimV2RateLimit_Object = MibScalar
cisPimV2RateLimit = _CisPimV2RateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 5),
    _CisPimV2RateLimit_Type()
)
cisPimV2RateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisPimV2RateLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisPimV2RateLimit.setUnits("packets per 30 seconds")
if mibBuilder.loadTexts:
    cisPimV2RateLimit.setDescription("Rate limit for PIMv2 packets per 30 seconds from a control plane address. If the packets exceed the rate, snooping will be stalled for a period of 30 second.")
_CisRateLimit_Type = Unsigned32
_CisRateLimit_Object = MibScalar
cisRateLimit = _CisRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 3, 6),
    _CisRateLimit_Type()
)
cisRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisRateLimit.setUnits("packets per second")
if mibBuilder.loadTexts:
    cisRateLimit.setDescription("Rate limit for incoming IGMP messages in packets per seconds, applied to each VLAN in the system. IGMP Snooping will be disabled on the corresponding VLAN if IGMP message incoming rate exceeds the limit, then enabled back automatically once IGMP join message rate is below the limit indicated by the corresponding instance value of this object. Setting value zero to this object means no limitation on IGMP incoming message rate.")
_CisVlanConfigInfo_ObjectIdentity = ObjectIdentity
cisVlanConfigInfo = _CisVlanConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4)
)
_CisVlanConfigTable_Object = MibTable
cisVlanConfigTable = _CisVlanConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cisVlanConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanConfigTable.setDescription("Table contains VLAN based configuration information for IGMP Snooping.")
_CisVlanConfigEntry_Object = MibTableRow
cisVlanConfigEntry = _CisVlanConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1)
)
cisVlanConfigEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisVlanIndex"),
)
if mibBuilder.loadTexts:
    cisVlanConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanConfigEntry.setDescription("An entry is created for each IGMP Snooping capable VLAN found in the device. An entry is removed if such VLAN becomes IGMP Snooping incapable or has been removed.")
_CisVlanIndex_Type = VlanIndex
_CisVlanIndex_Object = MibTableColumn
cisVlanIndex = _CisVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 1),
    _CisVlanIndex_Type()
)
cisVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanIndex.setDescription("This object indicates the VLAN in which IGMP Snooping is configured.")
_CisVlanIgmpSnoopingEnabled_Type = TruthValue
_CisVlanIgmpSnoopingEnabled_Object = MibTableColumn
cisVlanIgmpSnoopingEnabled = _CisVlanIgmpSnoopingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 2),
    _CisVlanIgmpSnoopingEnabled_Type()
)
cisVlanIgmpSnoopingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingEnabled.setDescription("When this object is set to 'true' IGMP Snooping is enabled on this VLAN else disabled.")
_CisVlanFastLeaveEnabled_Type = TruthValue
_CisVlanFastLeaveEnabled_Object = MibTableColumn
cisVlanFastLeaveEnabled = _CisVlanFastLeaveEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 3),
    _CisVlanFastLeaveEnabled_Type()
)
cisVlanFastLeaveEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanFastLeaveEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFastLeaveEnabled.setDescription("This object specifies whether Fast-Leave mechanism (also known as Immediate-Leave) is to be performed by IGMP Snooping or not. When enabled, IGMP Snooping will remove the interface from the group mentioned in the IGMP Leave message received on that interface without waiting for the IGMP Group-Specific Query to timeout to determine whether there are any more hosts on that interface for that group.")
_CisVlanIgmpSnoopingOperMode_Type = CisIgmpMode
_CisVlanIgmpSnoopingOperMode_Object = MibTableColumn
cisVlanIgmpSnoopingOperMode = _CisVlanIgmpSnoopingOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 4),
    _CisVlanIgmpSnoopingOperMode_Type()
)
cisVlanIgmpSnoopingOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingOperMode.setDescription("The object indicates the operational mode of IGMP Snooping. The object should return igmpOnly(2) or igmpCgmp(3) only.")


class _CisVlanIgmpSnoopingLearningMode_Type(Integer32):
    """Custom type cisVlanIgmpSnoopingLearningMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pimDvmrp", 1),
          ("cgmp", 2))
    )


_CisVlanIgmpSnoopingLearningMode_Type.__name__ = "Integer32"
_CisVlanIgmpSnoopingLearningMode_Object = MibTableColumn
cisVlanIgmpSnoopingLearningMode = _CisVlanIgmpSnoopingLearningMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 5),
    _CisVlanIgmpSnoopingLearningMode_Type()
)
cisVlanIgmpSnoopingLearningMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingLearningMode.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanIgmpSnoopingLearningMode.setDescription("This object specifies the multicast router port learning method for IGMP Snooping as described below: pimDvmrp(1) : Protocol Independent Multicast / Distance Vector Multicast Routing Protocol. cgmp(2) : Cisco Group Management Protocol.")
_CisVlanReportSuppressionEnabled_Type = TruthValue
_CisVlanReportSuppressionEnabled_Object = MibTableColumn
cisVlanReportSuppressionEnabled = _CisVlanReportSuppressionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 6),
    _CisVlanReportSuppressionEnabled_Type()
)
cisVlanReportSuppressionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanReportSuppressionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanReportSuppressionEnabled.setDescription("This object specifies whether Report Suppression is enabled for this VLAN.")


class _CisVlanLeaveQueryInterval_Type(Unsigned32):
    """Custom type cisVlanLeaveQueryInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisVlanLeaveQueryInterval_Type.__name__ = "Unsigned32"
_CisVlanLeaveQueryInterval_Object = MibTableColumn
cisVlanLeaveQueryInterval = _CisVlanLeaveQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 7),
    _CisVlanLeaveQueryInterval_Type()
)
cisVlanLeaveQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanLeaveQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanLeaveQueryInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cisVlanLeaveQueryInterval.setDescription("Specifies the IGMP Last Member Query Interval of this VLAN. Value of zero for this object indicates that IGMP leave timer is not configured for this VLAN. In that case, IGMP leave timer used in this VLAN is indicated by the value of cisLastMemberQueryInterval.")


class _CisVlanLastMemberQueryCount_Type(Unsigned32):
    """Custom type cisVlanLastMemberQueryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisVlanLastMemberQueryCount_Type.__name__ = "Unsigned32"
_CisVlanLastMemberQueryCount_Object = MibTableColumn
cisVlanLastMemberQueryCount = _CisVlanLastMemberQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 8),
    _CisVlanLastMemberQueryCount_Type()
)
cisVlanLastMemberQueryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanLastMemberQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanLastMemberQueryCount.setDescription("This object specifies the Last Member Query Count for this VLAN. Value of zero for this object indicates that Last Member Query Count is not configured for the VLAN. In that case, Last Member Query Count used in this VLAN is indicated by the value of cisLastMemberQueryCount.")


class _CisVlanRobustnessVariable_Type(Unsigned32):
    """Custom type cisVlanRobustnessVariable based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 7),
    )


_CisVlanRobustnessVariable_Type.__name__ = "Unsigned32"
_CisVlanRobustnessVariable_Object = MibTableColumn
cisVlanRobustnessVariable = _CisVlanRobustnessVariable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 9),
    _CisVlanRobustnessVariable_Type()
)
cisVlanRobustnessVariable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanRobustnessVariable.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanRobustnessVariable.setReference("RFC 3376, 8.1")
if mibBuilder.loadTexts:
    cisVlanRobustnessVariable.setDescription("This objects specifies the Robustness Variable for this VLAN. Value of zero for this object indicates that Robustness Variable is not configured for the VLAN. In that case, Robustness Variable used in this VLAN is indicated by the value of cisRobustnessVariable.")
_CisVlanTimeToLiveCheckEnabled_Type = TruthValue
_CisVlanTimeToLiveCheckEnabled_Object = MibTableColumn
cisVlanTimeToLiveCheckEnabled = _CisVlanTimeToLiveCheckEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 10),
    _CisVlanTimeToLiveCheckEnabled_Type()
)
cisVlanTimeToLiveCheckEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanTimeToLiveCheckEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanTimeToLiveCheckEnabled.setDescription("This objects specifies whether TTL check is enabled on this VLAN. Setting this object will only take effect when cisTimeToLiveCheckEnabled is 'true'.")
_CisVlanRouterAlertCheckEnabled_Type = TruthValue
_CisVlanRouterAlertCheckEnabled_Object = MibTableColumn
cisVlanRouterAlertCheckEnabled = _CisVlanRouterAlertCheckEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 1, 1, 11),
    _CisVlanRouterAlertCheckEnabled_Type()
)
cisVlanRouterAlertCheckEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanRouterAlertCheckEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanRouterAlertCheckEnabled.setDescription("This objects specifies whether checking of Router-Alert option is enabled for IGMP traffic in this VLAN. Setting this object will only take effect when cisRouterAlertCheckEnabled is 'true'.")
_CisIgmpQuerierTable_Object = MibTable
cisIgmpQuerierTable = _CisIgmpQuerierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cisIgmpQuerierTable.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierTable.setDescription("Table containing information regarding the IGMP Querier in the VLAN. The device can be configured to be the IGMP Querier for the VLAN. An IGMP Querier for the VLAN is selected by using a Querier Election process.")
_CisIgmpQuerierEntry_Object = MibTableRow
cisIgmpQuerierEntry = _CisIgmpQuerierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1)
)
cisIgmpQuerierEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierVlanIndex"),
)
if mibBuilder.loadTexts:
    cisIgmpQuerierEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierEntry.setDescription("An entry is created for each IGMP Snooping capable VLAN found in the device. An entry is removed if such VLAN becomes IGMP Snooping incapable or has been removed.")
_CisIgmpQuerierVlanIndex_Type = VlanIndex
_CisIgmpQuerierVlanIndex_Object = MibTableColumn
cisIgmpQuerierVlanIndex = _CisIgmpQuerierVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 1),
    _CisIgmpQuerierVlanIndex_Type()
)
cisIgmpQuerierVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisIgmpQuerierVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierVlanIndex.setDescription("The object indicates the VLAN that the Querier will send IGMP queries on.")
_CisIgmpQuerierEnabled_Type = TruthValue
_CisIgmpQuerierEnabled_Object = MibTableColumn
cisIgmpQuerierEnabled = _CisIgmpQuerierEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 2),
    _CisIgmpQuerierEnabled_Type()
)
cisIgmpQuerierEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierEnabled.setDescription("This object specifies whether IGMP Snooping Querier function is enabled on the VLAN. Setting this object to 'enable' will enable IGMP Snooping Querier function on this VLAN; Setting this object to 'false' will disable IGMP Snooping Querier function on this VLAN. Setting this object will only take effect when cisQuerierEnabled is 'true'. If IGMP Snooping Querier election is enabled in the system, this object also controls whether the device will participate in the IGMP Querier election in a VLAN. If the object is set to 'true', the device will participate to an election process to be a Querier. If the object is set to 'false' while the device is acting as the Querier in a VLAN, a new election will be activated to choose a different Querier.")


class _CisIgmpQuerierState_Type(Integer32):
    """Custom type cisIgmpQuerierState based on Integer32"""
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
        *(("disabled", 1),
          ("electing", 2),
          ("querier", 3),
          ("nonQuerier", 4),
          ("inactive", 5))
    )


_CisIgmpQuerierState_Type.__name__ = "Integer32"
_CisIgmpQuerierState_Object = MibTableColumn
cisIgmpQuerierState = _CisIgmpQuerierState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 3),
    _CisIgmpQuerierState_Type()
)
cisIgmpQuerierState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierState.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierState.setDescription("The object indicates the current state of the device as an IGMP Querier in a VLAN. disabled(1) : Querier function is disabled for this device in this VLAN. electing(2) : The device is in the election process of the Querier. querier(3) : The device is the current Querier in this VLAN. nonQuerier(4): The device has lost the election process of the Querier. inactive(5) : VLAN is inactive or not an Ethernet VLAN.")
_CisIgmpQuerierVersion_Type = CisIgmpVersion
_CisIgmpQuerierVersion_Object = MibTableColumn
cisIgmpQuerierVersion = _CisIgmpQuerierVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 4),
    _CisIgmpQuerierVersion_Type()
)
cisIgmpQuerierVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierVersion.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierVersion.setReference("RFC 3376")
if mibBuilder.loadTexts:
    cisIgmpQuerierVersion.setDescription("The object indicates the operational IGMP version of the Querier for the VLAN. IGMP version of the Querier is determined by the type of IGMP General Query received by the device.")
_CisIgmpQuerierAddressType_Type = InetAddressType
_CisIgmpQuerierAddressType_Object = MibTableColumn
cisIgmpQuerierAddressType = _CisIgmpQuerierAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 5),
    _CisIgmpQuerierAddressType_Type()
)
cisIgmpQuerierAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierAddressType.setDescription("The object indicates IP address type of the IGMP Querier for the VLAN.")
_CisIgmpQuerierAddress_Type = InetAddress
_CisIgmpQuerierAddress_Object = MibTableColumn
cisIgmpQuerierAddress = _CisIgmpQuerierAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 6),
    _CisIgmpQuerierAddress_Type()
)
cisIgmpQuerierAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierAddress.setDescription("The object indicates the operational IP address of the IGMP Querier for the VLAN.")
_CisIgmpQuerierInterface_Type = InterfaceIndex
_CisIgmpQuerierInterface_Object = MibTableColumn
cisIgmpQuerierInterface = _CisIgmpQuerierInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 7),
    _CisIgmpQuerierInterface_Type()
)
cisIgmpQuerierInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierInterface.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierInterface.setDescription("The object indicates the interface on which IGMP Querier is detected for the VLAN. The value of this object is zero if the device itself is acting as IGMP Querier for the VLAN.")


class _CisIgmpQuerierTcnQueryCount_Type(Unsigned32):
    """Custom type cisIgmpQuerierTcnQueryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisIgmpQuerierTcnQueryCount_Type.__name__ = "Unsigned32"
_CisIgmpQuerierTcnQueryCount_Object = MibTableColumn
cisIgmpQuerierTcnQueryCount = _CisIgmpQuerierTcnQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 8),
    _CisIgmpQuerierTcnQueryCount_Type()
)
cisIgmpQuerierTcnQueryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryCount.setDescription("Specifies the number of TCN queries to be executed upon receiving TCN on this VLAN. Value of zero for this object indicates that querier TCN query count is not configured for the VLAN.")


class _CisIgmpQuerierTcnQueryInterval_Type(Unsigned32):
    """Custom type cisIgmpQuerierTcnQueryInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisIgmpQuerierTcnQueryInterval_Type.__name__ = "Unsigned32"
_CisIgmpQuerierTcnQueryInterval_Object = MibTableColumn
cisIgmpQuerierTcnQueryInterval = _CisIgmpQuerierTcnQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 9),
    _CisIgmpQuerierTcnQueryInterval_Type()
)
cisIgmpQuerierTcnQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryInterval.setDescription("Specifies the TCN query interval time for this VLAN. Value of zero for this object indicates that querier TCN query interval is not configured for the VLAN. In that case, querier TCN query interval used in this VLAN is indicated by the value of cisQuerierTcnQueryInterval.")


class _CisIgmpQuerierTimerExpiry_Type(Unsigned32):
    """Custom type cisIgmpQuerierTimerExpiry based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisIgmpQuerierTimerExpiry_Type.__name__ = "Unsigned32"
_CisIgmpQuerierTimerExpiry_Object = MibTableColumn
cisIgmpQuerierTimerExpiry = _CisIgmpQuerierTimerExpiry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 10),
    _CisIgmpQuerierTimerExpiry_Type()
)
cisIgmpQuerierTimerExpiry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierTimerExpiry.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierTimerExpiry.setUnits("seconds")
if mibBuilder.loadTexts:
    cisIgmpQuerierTimerExpiry.setDescription("Specifies the querier expiration timer on this VLAN. Value of zero for this object indicates that querier expiration timer is not configured for the VLAN. In that case, querier expiration timer used in this VLAN is indicated by the value of cisQuerierTimerExpiry.")


class _CisIgmpQuerierMaxResponseTime_Type(Unsigned32):
    """Custom type cisIgmpQuerierMaxResponseTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisIgmpQuerierMaxResponseTime_Type.__name__ = "Unsigned32"
_CisIgmpQuerierMaxResponseTime_Object = MibTableColumn
cisIgmpQuerierMaxResponseTime = _CisIgmpQuerierMaxResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 11),
    _CisIgmpQuerierMaxResponseTime_Type()
)
cisIgmpQuerierMaxResponseTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierMaxResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierMaxResponseTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cisIgmpQuerierMaxResponseTime.setDescription("Specifies the Max Response Time value of queries generated by IGMP Snooping Querier on this VLAN. Value of zero for this object indicates that querier Max Response Time is not configured for the VLAN. In that case, querier Max Response Time used in this VLAN is indicated by the value of cisQuerierMaxResponseTime.")


class _CisIgmpQuerierQueryInterval_Type(Unsigned32):
    """Custom type cisIgmpQuerierQueryInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CisIgmpQuerierQueryInterval_Type.__name__ = "Unsigned32"
_CisIgmpQuerierQueryInterval_Object = MibTableColumn
cisIgmpQuerierQueryInterval = _CisIgmpQuerierQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 12),
    _CisIgmpQuerierQueryInterval_Type()
)
cisIgmpQuerierQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cisIgmpQuerierQueryInterval.setDescription("Specifies the interval between IGMP Queries to this VLAN. Value of zero for this object indicates that querier query interval is not configured for the VLAN. In that case, querier query interval used in this VLAN is indicated by the value of cisQuerierQueryInterval.")
_CisIgmpQuerierAdminAddressType_Type = InetAddressType
_CisIgmpQuerierAdminAddressType_Object = MibTableColumn
cisIgmpQuerierAdminAddressType = _CisIgmpQuerierAdminAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 13),
    _CisIgmpQuerierAdminAddressType_Type()
)
cisIgmpQuerierAdminAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminAddressType.setDescription("Specifies the administrative IP address type of the IGMP Querier of this VLAN.")
_CisIgmpQuerierAdminAddress_Type = InetAddress
_CisIgmpQuerierAdminAddress_Object = MibTableColumn
cisIgmpQuerierAdminAddress = _CisIgmpQuerierAdminAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 14),
    _CisIgmpQuerierAdminAddress_Type()
)
cisIgmpQuerierAdminAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminAddress.setDescription("Specifies the administrative Internet address of the IGMP Querier of this VLAN, when IGMP Snooping Querier function is enabled on this VLAN. The type of this address is determined by the value of cisIgmpQuerierAdminAddressType.")
_CisIgmpQuerierAdminVersion_Type = CisIgmpVersion
_CisIgmpQuerierAdminVersion_Object = MibTableColumn
cisIgmpQuerierAdminVersion = _CisIgmpQuerierAdminVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 15),
    _CisIgmpQuerierAdminVersion_Type()
)
cisIgmpQuerierAdminVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminVersion.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierAdminVersion.setDescription("Specifies the administrative version of the IGMP version that the Querier feature uses on this VLAN. Value 'unknown' indicates that the administrative version is not configured for IGMP Querier on this VLAN.")
_CisIgmpQuerierTcnQueryPending_Type = Counter32
_CisIgmpQuerierTcnQueryPending_Object = MibTableColumn
cisIgmpQuerierTcnQueryPending = _CisIgmpQuerierTcnQueryPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 4, 2, 1, 16),
    _CisIgmpQuerierTcnQueryPending_Type()
)
cisIgmpQuerierTcnQueryPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryPending.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierTcnQueryPending.setDescription("Indicates the remaining TCN queries in respond to TCN on this VLAN.")
_CisIfConfigInfo_ObjectIdentity = ObjectIdentity
cisIfConfigInfo = _CisIfConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 5)
)
_CisIfConfigTable_Object = MibTable
cisIfConfigTable = _CisIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cisIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cisIfConfigTable.setDescription("Table containing configuration information for IGMP Snooping on capable Layer two interfaces.")
_CisIfConfigEntry_Object = MibTableRow
cisIfConfigEntry = _CisIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 5, 1, 1)
)
cisIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cisIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisIfConfigEntry.setDescription("An entry is created for each Layer two interface capable of being flood with multicast traffic by IGMP Snooping.")
_CisIfTopoChangeFloodEnabled_Type = TruthValue
_CisIfTopoChangeFloodEnabled_Object = MibTableColumn
cisIfTopoChangeFloodEnabled = _CisIfTopoChangeFloodEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 5, 1, 1, 1),
    _CisIfTopoChangeFloodEnabled_Type()
)
cisIfTopoChangeFloodEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisIfTopoChangeFloodEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisIfTopoChangeFloodEnabled.setDescription("When this object is set to 'true' multicast traffic will be flooded on the port for cisTopoChangeFloodQueryCount of Igmp General Queries upon receiving a Topology Change Notification (TCN) for the VLAN to which the port belongs.")
_CisMulticastRouterInfo_ObjectIdentity = ObjectIdentity
cisMulticastRouterInfo = _CisMulticastRouterInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6)
)
_CisMcastRouterCfgTable_Object = MibTable
cisMcastRouterCfgTable = _CisMcastRouterCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cisMcastRouterCfgTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterCfgTable.setDescription("Table containing multicast router configuration information for IGMP Snooping. This table is deprecated and replaced by cisMcastRouterConfigTable.")
_CisMcastRouterCfgEntry_Object = MibTableRow
cisMcastRouterCfgEntry = _CisMcastRouterCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 1, 1)
)
cisMcastRouterCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterVlanIndex"),
)
if mibBuilder.loadTexts:
    cisMcastRouterCfgEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterCfgEntry.setDescription("An entry is created for each interface in the VLAN that is either learned or configured as multicast router port. A multicast router port is learned using the method specified by cisVlanIgmpSnoopingLearningMode.")
_CisMcastRouterVlanIndex_Type = VlanIndex
_CisMcastRouterVlanIndex_Object = MibTableColumn
cisMcastRouterVlanIndex = _CisMcastRouterVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 1, 1, 1),
    _CisMcastRouterVlanIndex_Type()
)
cisMcastRouterVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMcastRouterVlanIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterVlanIndex.setDescription("This object indicates the VLAN to which the multicast router port belongs.")


class _CisMcastRouterType_Type(Integer32):
    """Custom type cisMcastRouterType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2))
    )


_CisMcastRouterType_Type.__name__ = "Integer32"
_CisMcastRouterType_Object = MibTableColumn
cisMcastRouterType = _CisMcastRouterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 1, 1, 2),
    _CisMcastRouterType_Type()
)
cisMcastRouterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastRouterType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterType.setDescription("This object indicates if the multicast router port is a configured (static) or learned (dynamic) port.")
_CisMcastRouterRowStatus_Type = RowStatus
_CisMcastRouterRowStatus_Object = MibTableColumn
cisMcastRouterRowStatus = _CisMcastRouterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 1, 1, 3),
    _CisMcastRouterRowStatus_Type()
)
cisMcastRouterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMcastRouterRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterRowStatus.setDescription("This object is a conceptual row entry that allows to add or delete entries to or from the cisMcastRouterCfgTable. When creating an entry in this table 'createAndGo' method is used and the value of this object is set to 'active'. Deactivation of an 'active' entry is not allowed. When deleting an entry in this table 'destroy' method is used.")
_CisMcastRouterConfigTable_Object = MibTable
cisMcastRouterConfigTable = _CisMcastRouterConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cisMcastRouterConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigTable.setDescription("Table containing a list of multicast router used by IGMP snooping. An entry is created for every multicast router learnt by the system. An entry can also be created manually by user. Only entries which are manually created can be deleted from the table.")
_CisMcastRouterConfigEntry_Object = MibTableRow
cisMcastRouterConfigEntry = _CisMcastRouterConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2, 1)
)
cisMcastRouterConfigEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigVlanIndex"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cisMcastRouterConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigEntry.setDescription("A set of configuration and information regarding a single multicast router.")
_CisMcastRouterConfigVlanIndex_Type = VlanIndex
_CisMcastRouterConfigVlanIndex_Object = MibTableColumn
cisMcastRouterConfigVlanIndex = _CisMcastRouterConfigVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2, 1, 1),
    _CisMcastRouterConfigVlanIndex_Type()
)
cisMcastRouterConfigVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMcastRouterConfigVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigVlanIndex.setDescription("This object indicates the VLAN to which the multicast router port belongs.")


class _CisMcastRouterConfigRouterType_Type(Integer32):
    """Custom type cisMcastRouterConfigRouterType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2))
    )


_CisMcastRouterConfigRouterType_Type.__name__ = "Integer32"
_CisMcastRouterConfigRouterType_Object = MibTableColumn
cisMcastRouterConfigRouterType = _CisMcastRouterConfigRouterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2, 1, 2),
    _CisMcastRouterConfigRouterType_Type()
)
cisMcastRouterConfigRouterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastRouterConfigRouterType.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigRouterType.setDescription("This object indicates type of the multicast router. static: the multicast router is configured manually. dynamic: the multicast router is learned by the system.")


class _CisMcastRouterConfigStorageType_Type(StorageType):
    """Custom type cisMcastRouterConfigStorageType based on StorageType"""
    defaultValue = 2


_CisMcastRouterConfigStorageType_Type.__name__ = "StorageType"
_CisMcastRouterConfigStorageType_Object = MibTableColumn
cisMcastRouterConfigStorageType = _CisMcastRouterConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2, 1, 3),
    _CisMcastRouterConfigStorageType_Type()
)
cisMcastRouterConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMcastRouterConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigStorageType.setDescription("This object specifies the storage type of this conceptual row.")
_CisMcastRouterConfigRowStatus_Type = RowStatus
_CisMcastRouterConfigRowStatus_Object = MibTableColumn
cisMcastRouterConfigRowStatus = _CisMcastRouterConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 6, 2, 1, 4),
    _CisMcastRouterConfigRowStatus_Type()
)
cisMcastRouterConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMcastRouterConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisMcastRouterConfigRowStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. Once a row becomes active, value in any column within such row can not be modified.")
_CisMulticastGroupInfo_ObjectIdentity = ObjectIdentity
cisMulticastGroupInfo = _CisMulticastGroupInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7)
)
_CisMcastGroupTable_Object = MibTable
cisMcastGroupTable = _CisMcastGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cisMcastGroupTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupTable.setDescription("Table containing multicast group address information for IGMP Snooping.")
_CisMcastGroupEntry_Object = MibTableRow
cisMcastGroupEntry = _CisMcastGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1)
)
cisMcastGroupEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupAddressType"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupAddress"),
)
if mibBuilder.loadTexts:
    cisMcastGroupEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupEntry.setDescription("An entry is created by IGMP Snooping for each group learned in the VLAN.")
_CisMcastGroupVlanIndex_Type = VlanIndex
_CisMcastGroupVlanIndex_Object = MibTableColumn
cisMcastGroupVlanIndex = _CisMcastGroupVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 1),
    _CisMcastGroupVlanIndex_Type()
)
cisMcastGroupVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMcastGroupVlanIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupVlanIndex.setDescription("This object indicates the VLAN in which the group is learned.")
_CisMcastGroupAddressType_Type = InetAddressType
_CisMcastGroupAddressType_Object = MibTableColumn
cisMcastGroupAddressType = _CisMcastGroupAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 2),
    _CisMcastGroupAddressType_Type()
)
cisMcastGroupAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMcastGroupAddressType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupAddressType.setDescription("This object indicates IP multicast address type learned by IGMP Snooping.")


class _CisMcastGroupAddress_Type(InetAddress):
    """Custom type cisMcastGroupAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CisMcastGroupAddress_Type.__name__ = "InetAddress"
_CisMcastGroupAddress_Object = MibTableColumn
cisMcastGroupAddress = _CisMcastGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 3),
    _CisMcastGroupAddress_Type()
)
cisMcastGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMcastGroupAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupAddress.setDescription("This object indicates IP multicast address learned by IGMP Snooping.")


class _CisMcastGroupFilterMode_Type(Integer32):
    """Custom type cisMcastGroupFilterMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("include", 1),
          ("exclude", 2))
    )


_CisMcastGroupFilterMode_Type.__name__ = "Integer32"
_CisMcastGroupFilterMode_Object = MibTableColumn
cisMcastGroupFilterMode = _CisMcastGroupFilterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 4),
    _CisMcastGroupFilterMode_Type()
)
cisMcastGroupFilterMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastGroupFilterMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupFilterMode.setReference("RFC 3376")
if mibBuilder.loadTexts:
    cisMcastGroupFilterMode.setDescription("This object indicates the IGMP filter mode for this group. include(1) : reception of multicast packets sent to the group specified by cisMcastGroupAddress is requested only from the specified IPv4 source addresses listed in the IGMPv3 Membership Reports. exclude(2) : reception of multicast packets sent to the group specified by cisMcastGroupAddress is requested from all except from the list of IPv4 source addresses specified in the IGMPv3 Membership Reports. The filter mode is determined by the type of Group Record received in the IGMP Membership Report received by the device. Groups for which IGMPv1/v2 Membership Reports are received are considered to have a cisMcastGroupFilterMode of 'exclude'.")
_CisMcastGroupIgmpVersion_Type = CisIgmpVersion
_CisMcastGroupIgmpVersion_Object = MibTableColumn
cisMcastGroupIgmpVersion = _CisMcastGroupIgmpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 5),
    _CisMcastGroupIgmpVersion_Type()
)
cisMcastGroupIgmpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastGroupIgmpVersion.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupIgmpVersion.setDescription("This object indicates the IGMP version for the group. This is determined by the type of IGMP Membership Report received by the device.")
_CisMcastGroupIncludeHostCount_Type = Counter32
_CisMcastGroupIncludeHostCount_Object = MibTableColumn
cisMcastGroupIncludeHostCount = _CisMcastGroupIncludeHostCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 6),
    _CisMcastGroupIncludeHostCount_Type()
)
cisMcastGroupIncludeHostCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastGroupIncludeHostCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupIncludeHostCount.setDescription("This object indicates the number of hosts that are in INCLUDE mode for the group.")
_CisMcastGroupExcludeHostCount_Type = Counter32
_CisMcastGroupExcludeHostCount_Object = MibTableColumn
cisMcastGroupExcludeHostCount = _CisMcastGroupExcludeHostCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 7),
    _CisMcastGroupExcludeHostCount_Type()
)
cisMcastGroupExcludeHostCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastGroupExcludeHostCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupExcludeHostCount.setDescription("This object indicates the number of hosts that are in EXCLUDE mode for the group.")
_CisMcastGroupPortList_Type = CiscoPortList
_CisMcastGroupPortList_Object = MibTableColumn
cisMcastGroupPortList = _CisMcastGroupPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 1, 1, 8),
    _CisMcastGroupPortList_Type()
)
cisMcastGroupPortList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMcastGroupPortList.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupPortList.setDescription("This object indicates the set of ports on which IGMP Membership Reports are received for the group indicating interest to receive traffic sent to the group.")
_CisMulticastGroupTable_Object = MibTable
cisMulticastGroupTable = _CisMulticastGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cisMulticastGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupTable.setDescription("Table containing a list of multicast group information for IGMP Snooping.")
_CisMulticastGroupEntry_Object = MibTableRow
cisMulticastGroupEntry = _CisMulticastGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1)
)
cisMulticastGroupEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupCeVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupAddressType"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupAddress"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupSourceAddress"),
)
if mibBuilder.loadTexts:
    cisMulticastGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupEntry.setDescription("An entry of multicast group in the system. An entry is created for each group learned or configured in the system.")
_CisMulticastGroupVlanIndex_Type = VlanIndex
_CisMulticastGroupVlanIndex_Object = MibTableColumn
cisMulticastGroupVlanIndex = _CisMulticastGroupVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 1),
    _CisMulticastGroupVlanIndex_Type()
)
cisMulticastGroupVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupVlanIndex.setDescription("This object indicates the VLAN in which the group is learned or configured.")
_CisMulticastGroupCeVlanIndex_Type = VlanIndex
_CisMulticastGroupCeVlanIndex_Object = MibTableColumn
cisMulticastGroupCeVlanIndex = _CisMulticastGroupCeVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 2),
    _CisMulticastGroupCeVlanIndex_Type()
)
cisMulticastGroupCeVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupCeVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupCeVlanIndex.setDescription("This object indicates the Customer Equipment (CE) VLAN in which the group is learned or configured.")
_CisMulticastGroupAddressType_Type = InetAddressType
_CisMulticastGroupAddressType_Object = MibTableColumn
cisMulticastGroupAddressType = _CisMulticastGroupAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 3),
    _CisMulticastGroupAddressType_Type()
)
cisMulticastGroupAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupAddressType.setDescription("This object indicates the type of Internet address of the multicast group and source in this entry.")


class _CisMulticastGroupAddress_Type(InetAddress):
    """Custom type cisMulticastGroupAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CisMulticastGroupAddress_Type.__name__ = "InetAddress"
_CisMulticastGroupAddress_Object = MibTableColumn
cisMulticastGroupAddress = _CisMulticastGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 4),
    _CisMulticastGroupAddress_Type()
)
cisMulticastGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupAddress.setDescription("This object indicates IP multicast address of the group. Type of this address is indicated by cisMulticastGroupAddressType.")


class _CisMulticastGroupSourceAddress_Type(InetAddress):
    """Custom type cisMulticastGroupSourceAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CisMulticastGroupSourceAddress_Type.__name__ = "InetAddress"
_CisMulticastGroupSourceAddress_Object = MibTableColumn
cisMulticastGroupSourceAddress = _CisMulticastGroupSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 5),
    _CisMulticastGroupSourceAddress_Type()
)
cisMulticastGroupSourceAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceAddress.setDescription("This object indicates IP address of the source of the multicast traffic. Value of zero for this object indicates that the multicast traffic of the group indicated by the corresponding instance of cisMulticastGroupAddress can come from any source. Type of this address is indicated by cisMulticastGroupAddressType.")


class _CisMulticastGroupGroupType_Type(Integer32):
    """Custom type cisMulticastGroupGroupType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("static", 2))
    )


_CisMulticastGroupGroupType_Type.__name__ = "Integer32"
_CisMulticastGroupGroupType_Object = MibTableColumn
cisMulticastGroupGroupType = _CisMulticastGroupGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 6),
    _CisMulticastGroupGroupType_Type()
)
cisMulticastGroupGroupType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupGroupType.setDescription("This object indicates whether this multicast group is learned or manually configured on the device. dynamic(1): this multicast group is learned from multicast traffic on this VLAN. static(2) : this multicast group is manually configured on the device. The group type is set to 'static' unconditionally if a port is joining that group via configuration.")


class _CisMulticastGroupIgmpVersion_Type(Bits):
    """Custom type cisMulticastGroupIgmpVersion based on Bits"""
    namedValues = NamedValues(
        *(("igmpV1", 0),
          ("igmpV2", 1),
          ("igmpV3", 2))
    )

_CisMulticastGroupIgmpVersion_Type.__name__ = "Bits"
_CisMulticastGroupIgmpVersion_Object = MibTableColumn
cisMulticastGroupIgmpVersion = _CisMulticastGroupIgmpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 7),
    _CisMulticastGroupIgmpVersion_Type()
)
cisMulticastGroupIgmpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupIgmpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupIgmpVersion.setDescription("This object indicates the versions of IGMP packets received from this group.")
_CisMulticastGroupSourceUpTime_Type = Unsigned32
_CisMulticastGroupSourceUpTime_Object = MibTableColumn
cisMulticastGroupSourceUpTime = _CisMulticastGroupSourceUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 8),
    _CisMulticastGroupSourceUpTime_Type()
)
cisMulticastGroupSourceUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceUpTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceUpTime.setDescription("This object indicates the time (in seconds) since this source started sending multicast data for the multicast group.")
_CisMulticastGroupSourceExpires_Type = Unsigned32
_CisMulticastGroupSourceExpires_Object = MibTableColumn
cisMulticastGroupSourceExpires = _CisMulticastGroupSourceExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 9),
    _CisMulticastGroupSourceExpires_Type()
)
cisMulticastGroupSourceExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceExpires.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceExpires.setUnits("seconds")
if mibBuilder.loadTexts:
    cisMulticastGroupSourceExpires.setDescription("This object indicates the time (in seconds) the association of this source and the multicast group will be expired, if there is no host interests in receiving multicast data from it. This object has the value zero when value of the corresponding object cisMulticastGroupGroupType is 'static'.")
_CisMulticastGroupInclHostCount_Type = Counter32
_CisMulticastGroupInclHostCount_Object = MibTableColumn
cisMulticastGroupInclHostCount = _CisMulticastGroupInclHostCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 10),
    _CisMulticastGroupInclHostCount_Type()
)
cisMulticastGroupInclHostCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupInclHostCount.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupInclHostCount.setDescription("This object indicates the number of hosts that are in INCLUDE mode for the group.")
_CisMulticastGroupExclHostCount_Type = Counter32
_CisMulticastGroupExclHostCount_Object = MibTableColumn
cisMulticastGroupExclHostCount = _CisMulticastGroupExclHostCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 2, 1, 11),
    _CisMulticastGroupExclHostCount_Type()
)
cisMulticastGroupExclHostCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupExclHostCount.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupExclHostCount.setDescription("This object indicates the number of hosts that are in EXCLUDE mode for the group.")
_CisMulticastGroupPortListTable_Object = MibTable
cisMulticastGroupPortListTable = _CisMulticastGroupPortListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cisMulticastGroupPortListTable.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupPortListTable.setDescription("Table containing a list of ports joining multicast groups.")
_CisMulticastGroupPortListEntry_Object = MibTableRow
cisMulticastGroupPortListEntry = _CisMulticastGroupPortListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 3, 1)
)
cisMulticastGroupPortListEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupCeVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupAddressType"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupAddress"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupSourceAddress"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupPortRangeIndex"),
)
if mibBuilder.loadTexts:
    cisMulticastGroupPortListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupPortListEntry.setDescription("An entry containing a list of ports joining a multicast group.")
_CisMulticastGroupPortRangeIndex_Type = CiscoPortListRange
_CisMulticastGroupPortRangeIndex_Object = MibTableColumn
cisMulticastGroupPortRangeIndex = _CisMulticastGroupPortRangeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 3, 1, 1),
    _CisMulticastGroupPortRangeIndex_Type()
)
cisMulticastGroupPortRangeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupPortRangeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupPortRangeIndex.setDescription("This object indicates the bridge-port range of this row.")
_CisMulticastGroupPortList_Type = CiscoPortList
_CisMulticastGroupPortList_Object = MibTableColumn
cisMulticastGroupPortList = _CisMulticastGroupPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 3, 1, 2),
    _CisMulticastGroupPortList_Type()
)
cisMulticastGroupPortList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisMulticastGroupPortList.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupPortList.setDescription("The set of ports that joining a multicast group. It has the information of up to 2k ports with the port number starting from the information indicated in cisMcastPortRangeIndex object of the same row. For example, if the value of cisMcastPortRangeIndex is 'twoKto4K', the port number indicated in this object starting from 2049 and ending to 4096. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 4188).")
_CisMulticastGroupConfigTable_Object = MibTable
cisMulticastGroupConfigTable = _CisMulticastGroupConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cisMulticastGroupConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfigTable.setDescription("A list of configured multicast group and associated ports in the system.")
_CisMulticastGroupConfigEntry_Object = MibTableRow
cisMulticastGroupConfigEntry = _CisMulticastGroupConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1)
)
cisMulticastGroupConfigEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfCeVlanIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfAddressType"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfAddress"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfSourceAddress"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfPortRange"),
)
if mibBuilder.loadTexts:
    cisMulticastGroupConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfigEntry.setDescription("An entry of multicast group and its associated ports, which is configured manually.")
_CisMulticastGroupConfVlanIndex_Type = VlanIndex
_CisMulticastGroupConfVlanIndex_Object = MibTableColumn
cisMulticastGroupConfVlanIndex = _CisMulticastGroupConfVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 1),
    _CisMulticastGroupConfVlanIndex_Type()
)
cisMulticastGroupConfVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfVlanIndex.setDescription("This object specifies the VLAN in which the group is configured.")
_CisMulticastGroupConfCeVlanIndex_Type = VlanIndex
_CisMulticastGroupConfCeVlanIndex_Object = MibTableColumn
cisMulticastGroupConfCeVlanIndex = _CisMulticastGroupConfCeVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 2),
    _CisMulticastGroupConfCeVlanIndex_Type()
)
cisMulticastGroupConfCeVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfCeVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfCeVlanIndex.setDescription("This object specifies the Customer Equipment (CE) VLAN in which the group is configured.")
_CisMulticastGroupConfAddressType_Type = InetAddressType
_CisMulticastGroupConfAddressType_Object = MibTableColumn
cisMulticastGroupConfAddressType = _CisMulticastGroupConfAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 3),
    _CisMulticastGroupConfAddressType_Type()
)
cisMulticastGroupConfAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfAddressType.setDescription("This object specifies the type of Internet address of multicast group and source in this entry.")


class _CisMulticastGroupConfAddress_Type(InetAddress):
    """Custom type cisMulticastGroupConfAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CisMulticastGroupConfAddress_Type.__name__ = "InetAddress"
_CisMulticastGroupConfAddress_Object = MibTableColumn
cisMulticastGroupConfAddress = _CisMulticastGroupConfAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 4),
    _CisMulticastGroupConfAddress_Type()
)
cisMulticastGroupConfAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfAddress.setDescription("This object specifies IP address of the multicast group. Type of this address is indicated by cisMulticastGroupConfAddressType.")


class _CisMulticastGroupConfSourceAddress_Type(InetAddress):
    """Custom type cisMulticastGroupConfSourceAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CisMulticastGroupConfSourceAddress_Type.__name__ = "InetAddress"
_CisMulticastGroupConfSourceAddress_Object = MibTableColumn
cisMulticastGroupConfSourceAddress = _CisMulticastGroupConfSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 5),
    _CisMulticastGroupConfSourceAddress_Type()
)
cisMulticastGroupConfSourceAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfSourceAddress.setDescription("This object specifies the IP address of the source of the multicast traffic for this group. Value of zero for this object indicates that the multicast traffic of this group can come from any source. Type of this address is indicated by cisMulticastGroupConfAddressType.")
_CisMulticastGroupConfPortRange_Type = CiscoPortListRange
_CisMulticastGroupConfPortRange_Object = MibTableColumn
cisMulticastGroupConfPortRange = _CisMulticastGroupConfPortRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 6),
    _CisMulticastGroupConfPortRange_Type()
)
cisMulticastGroupConfPortRange.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisMulticastGroupConfPortRange.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfPortRange.setDescription("This object specifies the bridge-port range of this row..")
_CisMulticastGroupConfPortList_Type = CiscoPortList
_CisMulticastGroupConfPortList_Object = MibTableColumn
cisMulticastGroupConfPortList = _CisMulticastGroupConfPortList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 7),
    _CisMulticastGroupConfPortList_Type()
)
cisMulticastGroupConfPortList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMulticastGroupConfPortList.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfPortList.setDescription("The set of ports that are configured to join a multicast group. It has the information of up to 2k ports with the port number starting from the information indicated in cisMcastPortRangeIndex object of the same row. For example, if the value of cisMulticastGroupConfPortRange is 'twoKto4K', the port number indicated in this object starting from 2049 and ending to 4096. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 4188).")


class _CisMulticastGroupConfStorageType_Type(StorageType):
    """Custom type cisMulticastGroupConfStorageType based on StorageType"""
    defaultValue = 2


_CisMulticastGroupConfStorageType_Type.__name__ = "StorageType"
_CisMulticastGroupConfStorageType_Object = MibTableColumn
cisMulticastGroupConfStorageType = _CisMulticastGroupConfStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 8),
    _CisMulticastGroupConfStorageType_Type()
)
cisMulticastGroupConfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMulticastGroupConfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfStorageType.setDescription("This object specifies the storage type of this conceptual row.")
_CisMulticastGroupConfRowStatus_Type = RowStatus
_CisMulticastGroupConfRowStatus_Object = MibTableColumn
cisMulticastGroupConfRowStatus = _CisMulticastGroupConfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 7, 4, 1, 9),
    _CisMulticastGroupConfRowStatus_Type()
)
cisMulticastGroupConfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisMulticastGroupConfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfRowStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. Once a row becomes active, value in any column within such row can not be modified.")
_CisResourceLimitInfo_ObjectIdentity = ObjectIdentity
cisResourceLimitInfo = _CisResourceLimitInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 8)
)
_CisL2EntryLimit_Type = Unsigned32
_CisL2EntryLimit_Object = MibScalar
cisL2EntryLimit = _CisL2EntryLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 8, 1),
    _CisL2EntryLimit_Type()
)
cisL2EntryLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisL2EntryLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisL2EntryLimit.setDescription("Specifies the maximum number of Layer 2 multicast entries that IGMP Snooping can install in the Layer 2 forwarding table. For multicast groups not being installed in the Layer 2 forwarding table due to exceeding the limitation, their traffic will be flooded within the VLAN. Value of zero for this object indicates that there is no limitation on the number of Layer 2 multicast entries which can be installed in the Layer 2 forwarding table.")
_CisEntryTrackingLimit_Type = Unsigned32
_CisEntryTrackingLimit_Object = MibScalar
cisEntryTrackingLimit = _CisEntryTrackingLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 8, 2),
    _CisEntryTrackingLimit_Type()
)
cisEntryTrackingLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisEntryTrackingLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisEntryTrackingLimit.setDescription("Specifies the maximum number of entries that can be installed in the tracking database. Value of zero for this object indicates that no entry can be installed to the tracking database.")
_CisSourceOnlyPercentageScanLimit_Type = Percent
_CisSourceOnlyPercentageScanLimit_Object = MibScalar
cisSourceOnlyPercentageScanLimit = _CisSourceOnlyPercentageScanLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 8, 3),
    _CisSourceOnlyPercentageScanLimit_Type()
)
cisSourceOnlyPercentageScanLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisSourceOnlyPercentageScanLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyPercentageScanLimit.setDescription("Specifies the percentage of IGMP Snooping Source Only entries to be processed in each Source Only timeout period, in which they will be timed out in batches. Entries not processed due to this limitation will remain in the Layer 2 forwarding table. Value of zero for this object indicates that Source Only entries scan will not be performed.")
_CisSourceOnlyLearningLimit_Type = Unsigned32
_CisSourceOnlyLearningLimit_Object = MibScalar
cisSourceOnlyLearningLimit = _CisSourceOnlyLearningLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 8, 4),
    _CisSourceOnlyLearningLimit_Type()
)
cisSourceOnlyLearningLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisSourceOnlyLearningLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyLearningLimit.setDescription("Specifies the maximum number of Layer 2 multicast Source Only entries that IGMP Snooping can install in the Layer 2 forwarding table. If the number of multicast Source Only groups in the system exceeds this limit, snooping entries will not be installed for the over-limit groups and Source Only traffic for these groups will be flooded within the VLAN. Value of zero for this object indicates that there is no limitation on the number of Source Only entries which can be installed in the Layer 2 forwarding table.")
_CisQuerierConfigInfo_ObjectIdentity = ObjectIdentity
cisQuerierConfigInfo = _CisQuerierConfigInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9)
)
_CisQuerierEnabled_Type = TruthValue
_CisQuerierEnabled_Object = MibScalar
cisQuerierEnabled = _CisQuerierEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 1),
    _CisQuerierEnabled_Type()
)
cisQuerierEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierEnabled.setDescription("Specifies if IGMP Snooping Querier function is globally enabled at the device level. Setting this object to 'false' disabled IGMP Snooping Querier function globally, thus disabling the feature at each VLAN. Setting this object to 'true' enables IGMP Snooping Querier in the system, whether the feature is running at each VLAN or not is controlled by the corresponding entry in cisIgmpQuerierTable.")
_CisQuerierTcnQueryInterval_Type = Unsigned32
_CisQuerierTcnQueryInterval_Object = MibScalar
cisQuerierTcnQueryInterval = _CisQuerierTcnQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 2),
    _CisQuerierTcnQueryInterval_Type()
)
cisQuerierTcnQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryInterval.setDescription("Specifies the TCN query interval time when the device is acting as the active querier. This value will be used at each VLAN if value of the corresponding instance of cisIgmpQuerierTcnQueryInterval is not configured.")
_CisQuerierTimerExpiry_Type = Unsigned32
_CisQuerierTimerExpiry_Object = MibScalar
cisQuerierTimerExpiry = _CisQuerierTimerExpiry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 3),
    _CisQuerierTimerExpiry_Type()
)
cisQuerierTimerExpiry.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierTimerExpiry.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierTimerExpiry.setUnits("seconds")
if mibBuilder.loadTexts:
    cisQuerierTimerExpiry.setDescription("Specifies the querier expiration timer. This value will be used at each VLAN if value of the corresponding instance of cisIgmpQuerierTimerExpiry is not configured.")
_CisQuerierMaxResponseTime_Type = Unsigned32
_CisQuerierMaxResponseTime_Object = MibScalar
cisQuerierMaxResponseTime = _CisQuerierMaxResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 4),
    _CisQuerierMaxResponseTime_Type()
)
cisQuerierMaxResponseTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierMaxResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierMaxResponseTime.setUnits("one-tenth of second")
if mibBuilder.loadTexts:
    cisQuerierMaxResponseTime.setReference("RFC 3376")
if mibBuilder.loadTexts:
    cisQuerierMaxResponseTime.setDescription("Specifies the Max Response Time value of queries generated by IGMP Snooping Querier. This value will be used at each VLAN if value of the corresponding instance of cisIgmpQuerierMaxResponseTime is not configured.")
_CisQuerierQueryInterval_Type = Unsigned32
_CisQuerierQueryInterval_Object = MibScalar
cisQuerierQueryInterval = _CisQuerierQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 5),
    _CisQuerierQueryInterval_Type()
)
cisQuerierQueryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cisQuerierQueryInterval.setDescription("Specifies the interval between IGMP queries. This value will be used at each VLAN if value of the corresponding instance of cisIgmpQuerierQueryInterval is not configured.")
_CisQuerierAddressType_Type = InetAddressType
_CisQuerierAddressType_Object = MibScalar
cisQuerierAddressType = _CisQuerierAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 6),
    _CisQuerierAddressType_Type()
)
cisQuerierAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierAddressType.setDescription("This object indicates the type of Internet address of the IGMP Querier associating with this device when it is acting as an IGMP Snooping Querier.")
_CisQuerierAddress_Type = InetAddress
_CisQuerierAddress_Object = MibScalar
cisQuerierAddress = _CisQuerierAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 7),
    _CisQuerierAddress_Type()
)
cisQuerierAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierAddress.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierAddress.setDescription("Specifies the Internet address of the IGMP Querier associating with this device when it is acting as an IGMP Snooping Querier. This address will be used by IGMP Snooping Querier feature at each VLAN if no corresponding IGMP Snooping Querier is configured for that VLAN. The type of this address is determined by value of cisQuerierAddressType object.")
_CisQuerierVersion_Type = CisIgmpVersion
_CisQuerierVersion_Object = MibScalar
cisQuerierVersion = _CisQuerierVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 8),
    _CisQuerierVersion_Type()
)
cisQuerierVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierVersion.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierVersion.setDescription("Specifies the IGMP version that the Querier feature uses. This value will be used at each VLAN if value of the corresponding instance of cisIgmpQuerierAdminVersion is 'unknown'.")


class _CisQuerierTcnQueryCount_Type(Unsigned32):
    """Custom type cisQuerierTcnQueryCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CisQuerierTcnQueryCount_Type.__name__ = "Unsigned32"
_CisQuerierTcnQueryCount_Object = MibScalar
cisQuerierTcnQueryCount = _CisQuerierTcnQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 9, 9),
    _CisQuerierTcnQueryCount_Type()
)
cisQuerierTcnQueryCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryCount.setDescription("Specifies the number of TCN queries to be executed upon receiving TCN, when the device is acting as the active querier. This value will be used at each VLAN if value of the corresponding instance of cisVlanQuerierTcnQueryCount is not configured.")
_CisFilteringInfo_ObjectIdentity = ObjectIdentity
cisFilteringInfo = _CisFilteringInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10)
)
_CisIfLimitTable_Object = MibTable
cisIfLimitTable = _CisIfLimitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cisIfLimitTable.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTable.setDescription("Table containing a list of IGMP Snooping limit filters.")
_CisIfLimitEntry_Object = MibTableRow
cisIfLimitEntry = _CisIfLimitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1)
)
cisIfLimitEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisIfLimitVlanNumber"),
)
if mibBuilder.loadTexts:
    cisIfLimitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitEntry.setDescription("Entry containing IGMP Snooping limit filters. A limit filter can be applied on a Layer2 interface, and VLAN(s) carried by the interface when it is in trunk mode.")
_CisIfLimitVlanNumber_Type = VlanIndexOrZero
_CisIfLimitVlanNumber_Object = MibTableColumn
cisIfLimitVlanNumber = _CisIfLimitVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1, 1),
    _CisIfLimitVlanNumber_Type()
)
cisIfLimitVlanNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisIfLimitVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitVlanNumber.setDescription("Specifies the VLAN which IGMP Snooping filters configured in this entry will be applied on when the interface is in trunk mode. Value of zero indicates that the corresponding filters are applicable to every VLAN carried by the trunk when the interface is in trunk mode, or the interface itself if it is in not in trunk mode.")


class _CisIfLimitMax_Type(Unsigned32):
    """Custom type cisIfLimitMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CisIfLimitMax_Type.__name__ = "Unsigned32"
_CisIfLimitMax_Object = MibTableColumn
cisIfLimitMax = _CisIfLimitMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1, 2),
    _CisIfLimitMax_Type()
)
cisIfLimitMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitMax.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitMax.setDescription("Specifies the maximum number of IGMP group and channels that allowed on the interaface, or VLAN(s) carried by the interface if it is in trunk mode.")


class _CisIfLimitExcludeAccessGrp_Type(SnmpAdminString):
    """Custom type cisIfLimitExcludeAccessGrp based on SnmpAdminString"""
    defaultValue = OctetString("")


_CisIfLimitExcludeAccessGrp_Type.__name__ = "SnmpAdminString"
_CisIfLimitExcludeAccessGrp_Object = MibTableColumn
cisIfLimitExcludeAccessGrp = _CisIfLimitExcludeAccessGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1, 3),
    _CisIfLimitExcludeAccessGrp_Type()
)
cisIfLimitExcludeAccessGrp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitExcludeAccessGrp.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitExcludeAccessGrp.setDescription("Specifies the access group that is excluded from the filter configured via cisIfLimitMax.")


class _CisIfLimitStorageType_Type(StorageType):
    """Custom type cisIfLimitStorageType based on StorageType"""
    defaultValue = 2


_CisIfLimitStorageType_Type.__name__ = "StorageType"
_CisIfLimitStorageType_Object = MibTableColumn
cisIfLimitStorageType = _CisIfLimitStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1, 4),
    _CisIfLimitStorageType_Type()
)
cisIfLimitStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitStorageType.setDescription("Specifies the storage type of this conceptual row.")
_CisIfLimitRowStatus_Type = RowStatus
_CisIfLimitRowStatus_Object = MibTableColumn
cisIfLimitRowStatus = _CisIfLimitRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 1, 1, 5),
    _CisIfLimitRowStatus_Type()
)
cisIfLimitRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitRowStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. All writable objects in this row may be modified at any time.")
_CisIfLimitTotalTable_Object = MibTable
cisIfLimitTotalTable = _CisIfLimitTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2)
)
if mibBuilder.loadTexts:
    cisIfLimitTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalTable.setDescription("Table containing a list of IGMP Snooping total limit filters.")
_CisIfLimitTotalEntry_Object = MibTableRow
cisIfLimitTotalEntry = _CisIfLimitTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2, 1)
)
cisIfLimitTotalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cisIfLimitTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalEntry.setDescription("Entry containing IGMP Snooping total limit filters for a Layer 2 interface.")


class _CisIfLimitTotalLimitMax_Type(Unsigned32):
    """Custom type cisIfLimitTotalLimitMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CisIfLimitTotalLimitMax_Type.__name__ = "Unsigned32"
_CisIfLimitTotalLimitMax_Object = MibTableColumn
cisIfLimitTotalLimitMax = _CisIfLimitTotalLimitMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2, 1, 1),
    _CisIfLimitTotalLimitMax_Type()
)
cisIfLimitTotalLimitMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitTotalLimitMax.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalLimitMax.setDescription("Specifies the maximum total number of IGMP group or channels that allows on all VLANs carried by the interaface when it is in trunk mode.")
_CisIfLimitTotalExcludeAccessGrp_Type = SnmpAdminString
_CisIfLimitTotalExcludeAccessGrp_Object = MibTableColumn
cisIfLimitTotalExcludeAccessGrp = _CisIfLimitTotalExcludeAccessGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2, 1, 2),
    _CisIfLimitTotalExcludeAccessGrp_Type()
)
cisIfLimitTotalExcludeAccessGrp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitTotalExcludeAccessGrp.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalExcludeAccessGrp.setDescription("Specifies the access group that is excluded from the limitation specified by cisIfToltalLimitChannelsAllowed.")


class _CisIfLimitTotalStorageType_Type(StorageType):
    """Custom type cisIfLimitTotalStorageType based on StorageType"""
    defaultValue = 2


_CisIfLimitTotalStorageType_Type.__name__ = "StorageType"
_CisIfLimitTotalStorageType_Object = MibTableColumn
cisIfLimitTotalStorageType = _CisIfLimitTotalStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2, 1, 3),
    _CisIfLimitTotalStorageType_Type()
)
cisIfLimitTotalStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitTotalStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalStorageType.setDescription("Specifies the storage type of this conceptual row.")
_CisIfLimitTotalRowStatus_Type = RowStatus
_CisIfLimitTotalRowStatus_Object = MibTableColumn
cisIfLimitTotalRowStatus = _CisIfLimitTotalRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 2, 1, 4),
    _CisIfLimitTotalRowStatus_Type()
)
cisIfLimitTotalRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfLimitTotalRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalRowStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. All writable objects in this row may be modified at any time.")
_CisIfAccessGroupTable_Object = MibTable
cisIfAccessGroupTable = _CisIfAccessGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3)
)
if mibBuilder.loadTexts:
    cisIfAccessGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupTable.setDescription("Table containing a list of IGMP Snooping filters based on access-group.")
_CisIfAccessGroupEntry_Object = MibTableRow
cisIfAccessGroupEntry = _CisIfAccessGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3, 1)
)
cisIfAccessGroupEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisIfAccessGroupVlan"),
)
if mibBuilder.loadTexts:
    cisIfAccessGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupEntry.setDescription("An IGMP Snooping access-group filter, containing an access control list describing which IGMP groups or channels can be joined on the interface, and/or on which specific VLAN(s) the filter should be applied when the interface is in trunk mode.")
_CisIfAccessGroupVlan_Type = VlanIndexOrZero
_CisIfAccessGroupVlan_Object = MibTableColumn
cisIfAccessGroupVlan = _CisIfAccessGroupVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3, 1, 1),
    _CisIfAccessGroupVlan_Type()
)
cisIfAccessGroupVlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisIfAccessGroupVlan.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupVlan.setDescription("Specifies the VLAN which IGMP Snooping filters configured in this entry will be applied on when the interface is in trunk mode. Value of zero indicates that the corresponding filters are applicable to every VLAN carried by the trunk when the interface is in trunk mode, or the interface itself if it is in not in trunk mode.")


class _CisIfAccessGroupsChannelsAllowed_Type(SnmpAdminString):
    """Custom type cisIfAccessGroupsChannelsAllowed based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CisIfAccessGroupsChannelsAllowed_Type.__name__ = "SnmpAdminString"
_CisIfAccessGroupsChannelsAllowed_Object = MibTableColumn
cisIfAccessGroupsChannelsAllowed = _CisIfAccessGroupsChannelsAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3, 1, 2),
    _CisIfAccessGroupsChannelsAllowed_Type()
)
cisIfAccessGroupsChannelsAllowed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfAccessGroupsChannelsAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupsChannelsAllowed.setDescription("Specifies the access group to indicate which IGMP groups or channels can be joined.")


class _CisIfAccessGroupStorageType_Type(StorageType):
    """Custom type cisIfAccessGroupStorageType based on StorageType"""
    defaultValue = 2


_CisIfAccessGroupStorageType_Type.__name__ = "StorageType"
_CisIfAccessGroupStorageType_Object = MibTableColumn
cisIfAccessGroupStorageType = _CisIfAccessGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3, 1, 3),
    _CisIfAccessGroupStorageType_Type()
)
cisIfAccessGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfAccessGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupStorageType.setDescription("Specifies the storage type of this conceptual row.")
_CisIfAccessGroupRowStatus_Type = RowStatus
_CisIfAccessGroupRowStatus_Object = MibTableColumn
cisIfAccessGroupRowStatus = _CisIfAccessGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 3, 1, 4),
    _CisIfAccessGroupRowStatus_Type()
)
cisIfAccessGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisIfAccessGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupRowStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. Once a row becomes active, value in any column within such row can not be modified.")
_CisVlanFilterConfigTable_Object = MibTable
cisVlanFilterConfigTable = _CisVlanFilterConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4)
)
if mibBuilder.loadTexts:
    cisVlanFilterConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterConfigTable.setDescription("Table containing a list of VLAN. An entry will exist for each VLAN which supports IGMP Snooping feature.")
_CisVlanFilterConfigEntry_Object = MibTableRow
cisVlanFilterConfigEntry = _CisVlanFilterConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4, 1)
)
cisVlanFilterConfigEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisVlanIndex"),
)
if mibBuilder.loadTexts:
    cisVlanFilterConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterConfigEntry.setDescription("Entry containing IGMP Snooping filters configuration for a particular VLAN.")
_CisVlanFilterAccessGroup_Type = SnmpAdminString
_CisVlanFilterAccessGroup_Object = MibTableColumn
cisVlanFilterAccessGroup = _CisVlanFilterAccessGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4, 1, 1),
    _CisVlanFilterAccessGroup_Type()
)
cisVlanFilterAccessGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanFilterAccessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterAccessGroup.setDescription("Specifies the access group to control which IGMP group or channels can be joined on this VLAN. A zero length string of this instance indicates that there is no access-group based filter applied to this VLAN.")
_CisVlanFilterLimitMax_Type = Unsigned32
_CisVlanFilterLimitMax_Object = MibTableColumn
cisVlanFilterLimitMax = _CisVlanFilterLimitMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4, 1, 2),
    _CisVlanFilterLimitMax_Type()
)
cisVlanFilterLimitMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanFilterLimitMax.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterLimitMax.setDescription("Specifies the maximum number of IGMP groups or channels that allows on each switch port in this VLAN, or trunk ports carrying this VLAN. Value of zero indicates that there is no limit of number of IGMP groups or channels that can be joined on switch ports in this VLAN, or trunk ports carrying this VLAN.")
_CisVlanFilterLimitExclAccessGrp_Type = SnmpAdminString
_CisVlanFilterLimitExclAccessGrp_Object = MibTableColumn
cisVlanFilterLimitExclAccessGrp = _CisVlanFilterLimitExclAccessGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4, 1, 3),
    _CisVlanFilterLimitExclAccessGrp_Type()
)
cisVlanFilterLimitExclAccessGrp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanFilterLimitExclAccessGrp.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterLimitExclAccessGrp.setDescription("Specifies the access group that is excluded from the filter configured via cisVlanFilterLimitMax.")
_CisVlanFilterMinVersionAllowed_Type = CisIgmpVersion
_CisVlanFilterMinVersionAllowed_Object = MibTableColumn
cisVlanFilterMinVersionAllowed = _CisVlanFilterMinVersionAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 4, 1, 4),
    _CisVlanFilterMinVersionAllowed_Type()
)
cisVlanFilterMinVersionAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanFilterMinVersionAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterMinVersionAllowed.setDescription("Specifies the minimum version of IGMP hosts allowed on this VLAN. Value 'unknown' is not configurable for this object.")
_CisFilterStatsTable_Object = MibTable
cisFilterStatsTable = _CisFilterStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5)
)
if mibBuilder.loadTexts:
    cisFilterStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterStatsTable.setDescription("A table containing statistics information about IGMP Snooping filters in the system. An entry is created for each IGMP Snooping capable interface in the system, or each VLAN carried by an interface when it is in trunk mode.")
_CisFilterStatsEntry_Object = MibTableRow
cisFilterStatsEntry = _CisFilterStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1)
)
cisFilterStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisFilterStatsVlanNumber"),
)
if mibBuilder.loadTexts:
    cisFilterStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterStatsEntry.setDescription("An entry providing statistic information about IGMP Snooping filter on an IGMP Snooping capable interface, or on a VLAN that the interface carries when it is in trunk mode.")
_CisFilterStatsVlanNumber_Type = VlanIndexOrZero
_CisFilterStatsVlanNumber_Object = MibTableColumn
cisFilterStatsVlanNumber = _CisFilterStatsVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1, 1),
    _CisFilterStatsVlanNumber_Type()
)
cisFilterStatsVlanNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisFilterStatsVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterStatsVlanNumber.setDescription("Indicates the VLAN which the entry provides statistics information for, when the interface is in trunk mode. Value of zero indicates that statistics information provided in this entry is for the interface that is in access-mode.")
_CisFilterAccessGroupDenied_Type = Counter32
_CisFilterAccessGroupDenied_Object = MibTableColumn
cisFilterAccessGroupDenied = _CisFilterAccessGroupDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1, 2),
    _CisFilterAccessGroupDenied_Type()
)
cisFilterAccessGroupDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisFilterAccessGroupDenied.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterAccessGroupDenied.setDescription("Indicates the number of join-request denied due to Access-Group filter on the interface, or on the VLAN indicated by the value of cisFilterStatsVlanNumber when the interface is in trunk mode.")
_CisFilterLimitDenied_Type = Counter32
_CisFilterLimitDenied_Object = MibTableColumn
cisFilterLimitDenied = _CisFilterLimitDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1, 3),
    _CisFilterLimitDenied_Type()
)
cisFilterLimitDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisFilterLimitDenied.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterLimitDenied.setDescription("Indicates the number of join-request denied due to exceeding the maximum number of IGMP groups or channels allowed on the interface, or on the VLAN indicated by the value of cisFilterStatsVlanNumber when the interface is in trunk mode.")
_CisFilterTotalLimitDenied_Type = Counter32
_CisFilterTotalLimitDenied_Object = MibTableColumn
cisFilterTotalLimitDenied = _CisFilterTotalLimitDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1, 4),
    _CisFilterTotalLimitDenied_Type()
)
cisFilterTotalLimitDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisFilterTotalLimitDenied.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterTotalLimitDenied.setDescription("Indicates the number of join-request denied due to exceeding the maximum number of IGMP groups or channels across all VLANs on the interface, when it is in trunk mode.")
_CisFilterMinVersionDenied_Type = Counter32
_CisFilterMinVersionDenied_Object = MibTableColumn
cisFilterMinVersionDenied = _CisFilterMinVersionDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 10, 5, 1, 5),
    _CisFilterMinVersionDenied_Type()
)
cisFilterMinVersionDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisFilterMinVersionDenied.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterMinVersionDenied.setDescription("Indicates the number of join-request denied due to originating from hosts with lower than minimum required IGMP version on the interface.")
_CisExplicitTrackingInfo_ObjectIdentity = ObjectIdentity
cisExplicitTrackingInfo = _CisExplicitTrackingInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 11)
)
_CisVlanExplicitTrackingTable_Object = MibTable
cisVlanExplicitTrackingTable = _CisVlanExplicitTrackingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 11, 1)
)
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingTable.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingTable.setDescription("Table containing configuration information of Explicit Tracking for IGMP in the system. Explicit Tracking allows the device to track the IGMP membership status of all hosts in the system that respond to IGMP Membership Queries. Tracking information is used to build the explicit-tracking database to serve for fast-leave processing for IGMPv3 hosts, proxy reporting and statistic collection. An entry is created for each IGMP Snooping capable VLAN found in the device.")
_CisVlanExplicitTrackingEntry_Object = MibTableRow
cisVlanExplicitTrackingEntry = _CisVlanExplicitTrackingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 11, 1, 1)
)
cisVlanExplicitTrackingEntry.setIndexNames(
    (0, "CISCO-IGMP-SNOOPING-MIB", "cisVlanIndex"),
)
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingEntry.setDescription("An entry of Explicit Tracking configuration for a corresponding VLAN.")
_CisVlanExplicitTrackingEnabled_Type = TruthValue
_CisVlanExplicitTrackingEnabled_Object = MibTableColumn
cisVlanExplicitTrackingEnabled = _CisVlanExplicitTrackingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 11, 1, 1, 1),
    _CisVlanExplicitTrackingEnabled_Type()
)
cisVlanExplicitTrackingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingEnabled.setDescription("This object specifies whether Explicit Tracking is enabled on this VLAN.")


class _CisVlanExplicitTrackingLimit_Type(Integer32):
    """Custom type cisVlanExplicitTrackingLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2147483647, 2147483647),
    )


_CisVlanExplicitTrackingLimit_Type.__name__ = "Integer32"
_CisVlanExplicitTrackingLimit_Object = MibTableColumn
cisVlanExplicitTrackingLimit = _CisVlanExplicitTrackingLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 1, 11, 1, 1, 2),
    _CisVlanExplicitTrackingLimit_Type()
)
cisVlanExplicitTrackingLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingLimit.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingLimit.setDescription("This object specifies the maximum number of entries that can be installed in the explicit-tracking database for this VLAN. Value of zero for this object indicates that tracking information for this VLAN will not be installed to the explicit-tracking database for this VLAN. Value of -1 for this object indicates that there is no limitation on the number of entries that can be installed to the explicit-tracking database for this VLAN.")
_CisMIBConformance_ObjectIdentity = ObjectIdentity
cisMIBConformance = _CisMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2)
)
_CisMIBCompliances_ObjectIdentity = ObjectIdentity
cisMIBCompliances = _CisMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1)
)
_CisMIBGroups_ObjectIdentity = ObjectIdentity
cisMIBGroups = _CisMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2)
)

# Managed Objects groups

cisSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 1)
)
cisSystemGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpSnoopingEnabled")
)
if mibBuilder.loadTexts:
    cisSystemGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisSystemGroup.setDescription("A collection of object(s) providing global system information about, and control over, IGMP Snooping protocol operation on device.")

cisSystemV2Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 2)
)
cisSystemV2Group.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisFastLeaveEnabled")
)
if mibBuilder.loadTexts:
    cisSystemV2Group.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisSystemV2Group.setDescription("A collection of additional objects providing global system information about, and control over, IGMPv2 Snooping protocol operation on the device.")

cisSystemV3Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 3)
)
cisSystemV3Group.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisV3ProcessEnabledAdminStatus"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3ProcessEnabledOperStatus"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFastBlockEnabled"))
)
if mibBuilder.loadTexts:
    cisSystemV3Group.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisSystemV3Group.setDescription("A collection of additional objects providing global system information about, and control over, IGMPv3 Snooping protocol operation on the device.")

cisStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 4)
)
cisStatsGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisTxGeneralQueries"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTxGroupSpecificQueries"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTxReports"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTxLeaves"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxGeneralQueries"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxGroupSpecificQueries"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxReports"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxLeaves"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxValidPackets"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxInvalidPackets"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxOtherPackets"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxMACGeneralQueries"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRxTopoNotifications"))
)
if mibBuilder.loadTexts:
    cisStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisStatsGroup.setDescription("A collection of object(s) providing statistics information of IGMP Snooping version 1 and 2.")

cisV3StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 5)
)
cisV3StatsGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisV3Allows"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3Blocks"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3IsIncluded"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3IsExcluded"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3ToIncluded"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3ToExcluded"))
)
if mibBuilder.loadTexts:
    cisV3StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisV3StatsGroup.setDescription("A collection of object(s) providing additional statistics information of IGMPv3 Snooping.")

cisBaseConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 6)
)
cisBaseConfigGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpSnoopingEnabled")
)
if mibBuilder.loadTexts:
    cisBaseConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisBaseConfigGroup.setDescription("A basic collection of object(s) providing IGMP Snooping global configuration.")

cisGlobalIgmpV3ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 7)
)
cisGlobalIgmpV3ConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisV3ProcessEnabledAdminStatus"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3ProcessEnabledOperStatus"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFastBlockEnabled"))
)
if mibBuilder.loadTexts:
    cisGlobalIgmpV3ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisGlobalIgmpV3ConfigGroup.setDescription("A collection of global IGMPv3 Snooping related objects.")

cisGlobalIgmpV3InfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 8)
)
cisGlobalIgmpV3InfoGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisV3SnoopingSupport")
)
if mibBuilder.loadTexts:
    cisGlobalIgmpV3InfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisGlobalIgmpV3InfoGroup.setDescription("A collection of global IGMPv3 Snooping related objects.")

cisExtConfig1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 9)
)
cisExtConfig1Group.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisFastLeaveEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisAdminMode"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisOperMode"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisLeaveQueryType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisAddressAliasingMode"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFallbackTime"))
)
if mibBuilder.loadTexts:
    cisExtConfig1Group.setStatus("current")
if mibBuilder.loadTexts:
    cisExtConfig1Group.setDescription("A miscellaneous collection of object(s) for the device that supports global IGMP Snooping configuration.")

cisExtConfig2Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 10)
)
cisExtConfig2Group.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisReportSuppressionEnabled")
)
if mibBuilder.loadTexts:
    cisExtConfig2Group.setStatus("current")
if mibBuilder.loadTexts:
    cisExtConfig2Group.setDescription("An extended collection of miscellaneous global configuration IGMP Snooping objects.")

cisGlobalTcnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 11)
)
cisGlobalTcnGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisTopoChangeFloodQueryCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTopoChangeQuerySolicitEnabled"))
)
if mibBuilder.loadTexts:
    cisGlobalTcnGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisGlobalTcnGroup.setDescription("A collection of global Topology Change Notification (TCN) related configuration objects.")

cisGlobalSourceOnlyLearnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 12)
)
cisGlobalSourceOnlyLearnGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyLearningEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyEntryAgeTime"))
)
if mibBuilder.loadTexts:
    cisGlobalSourceOnlyLearnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisGlobalSourceOnlyLearnGroup.setDescription("A collection of global Source Only entry learning objects.")

cisRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 13)
)
cisRateLimitGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisGeneralQueryRateLimit"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisDvmrpRateLimit"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMospf1RateLimit"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMospf2RateLimit"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisPimV2RateLimit"))
)
if mibBuilder.loadTexts:
    cisRateLimitGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisRateLimitGroup.setDescription("A collection of object(s) providing rate-limit information of protocol packets handling in IGMP Snooping.")

cisVlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 14)
)
cisVlanConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisVlanIgmpSnoopingEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanFastLeaveEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanIgmpSnoopingOperMode"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanIgmpSnoopingLearningMode"))
)
if mibBuilder.loadTexts:
    cisVlanConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanConfigGroup.setDescription("A collectoin of objects for VLAN configuration of IGMP Snooping.")

cisIgmpQuerierConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 15)
)
cisIgmpQuerierConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierState"))
)
if mibBuilder.loadTexts:
    cisIgmpQuerierConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierConfigGroup.setDescription("A collection of object(s) for IGMP Querier configuration of IGMP Snooping.")

cisIgmpQuerierInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 16)
)
cisIgmpQuerierInfoGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierVersion"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierAddressType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierAddress"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierInterface"))
)
if mibBuilder.loadTexts:
    cisIgmpQuerierInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierInfoGroup.setDescription("A collection of object(s) for IGMP Querier information.")

cisMcastRouterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 17)
)
cisMcastRouterConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterRowStatus"))
)
if mibBuilder.loadTexts:
    cisMcastRouterConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastRouterConfigGroup.setDescription("A collection of object(s) providing multicast router port information.")

cisMcastGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 18)
)
cisMcastGroupInfoGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupFilterMode"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupIgmpVersion"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupIncludeHostCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupExcludeHostCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupPortList"))
)
if mibBuilder.loadTexts:
    cisMcastGroupInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisMcastGroupInfoGroup.setDescription("A collection of object(s) providing multicast group information.")

cisIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 19)
)
cisIfConfigGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisIfTopoChangeFloodEnabled")
)
if mibBuilder.loadTexts:
    cisIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIfConfigGroup.setDescription("A collection of object(s) providing IGMP Snoop configuration on an interface.")

cisL2EntryLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 20)
)
cisL2EntryLimitGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisL2EntryLimit")
)
if mibBuilder.loadTexts:
    cisL2EntryLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisL2EntryLimitGroup.setDescription("A collection of object(s) providing Layer 2 multicast entries limit configuration and information in IGMP Snooping.")

cisTrackingLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 21)
)
cisTrackingLimitGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisEntryTrackingLimit")
)
if mibBuilder.loadTexts:
    cisTrackingLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisTrackingLimitGroup.setDescription("A collection of object(s) providing configuration and information of tracking database limitation in IGMP Snooping.")

cisSourceOnlyLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 22)
)
cisSourceOnlyLimitGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyPercentageScanLimit"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyLearningLimit"))
)
if mibBuilder.loadTexts:
    cisSourceOnlyLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyLimitGroup.setDescription("A collection of object(s) providing Source Only learning limit configuration and information in IGMP Snooping.")

cisRateLimitGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 23)
)
cisRateLimitGroup2.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisRateLimit")
)
if mibBuilder.loadTexts:
    cisRateLimitGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cisRateLimitGroup2.setDescription("A collection of object(s) providing additional rate-limit information of protocol packets handling in IGMP Snooping.")

cisVlanConfigGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 24)
)
cisVlanConfigGroup2.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisVlanReportSuppressionEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanLeaveQueryInterval"))
)
if mibBuilder.loadTexts:
    cisVlanConfigGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanConfigGroup2.setDescription("A collection of object(s) providing per VLAN configuration of Report Suppression and Leave Query Interval for IGMP Snooping.")

cisSourceOnlyAgeTimerInSecGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 25)
)
cisSourceOnlyAgeTimerInSecGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyLearningEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyEntryAgingTime"))
)
if mibBuilder.loadTexts:
    cisSourceOnlyAgeTimerInSecGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisSourceOnlyAgeTimerInSecGroup.setDescription("A collection of object(s) providing configuration and information of Source Only learning control and age timer in seconds.")

cisMulticastGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 26)
)
cisMulticastGroupInfoGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupGroupType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupIgmpVersion"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupSourceUpTime"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupSourceExpires"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupInclHostCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupExclHostCount"))
)
if mibBuilder.loadTexts:
    cisMulticastGroupInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupInfoGroup.setDescription("A collection of object(s) providing information of multicast group.")

cisMulticastGroupPortInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 27)
)
cisMulticastGroupPortInfoGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupPortList")
)
if mibBuilder.loadTexts:
    cisMulticastGroupPortInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupPortInfoGroup.setDescription("A collection of object(s) providing information of ports joining multicast groups.")

cisMulticastGroupConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 28)
)
cisMulticastGroupConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfPortList"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfStorageType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfRowStatus"))
)
if mibBuilder.loadTexts:
    cisMulticastGroupConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastGroupConfigGroup.setDescription("A collection of object(s) providing configuration of multicast groups in the system.")

cisMulticastRouterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 29)
)
cisMulticastRouterConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigRouterType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigStorageType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigRowStatus"))
)
if mibBuilder.loadTexts:
    cisMulticastRouterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisMulticastRouterConfigGroup.setDescription("A collection of object(s) providing configuration and information of multicast router ports in the system.")

cisLeaveQueryConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 30)
)
cisLeaveQueryConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisLastMemberQueryCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisLastMemberQueryInterval"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanLastMemberQueryCount"))
)
if mibBuilder.loadTexts:
    cisLeaveQueryConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisLeaveQueryConfigGroup.setDescription("A collection of object(s) providing configuration and information of Leave Query for IGMP Snooping.")

cisQuerierGlobalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 31)
)
cisQuerierGlobalConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisQuerierEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierTcnQueryInterval"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierTimerExpiry"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierMaxResponseTime"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierQueryInterval"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierAddressType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierAddress"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierVersion"))
)
if mibBuilder.loadTexts:
    cisQuerierGlobalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierGlobalConfigGroup.setDescription("A collection of object(s) providing global configuration of Querier function in the system.")

cisIgmpQuerierConfigExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 32)
)
cisIgmpQuerierConfigExtGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierTcnQueryCount"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierTcnQueryInterval"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierTimerExpiry"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierMaxResponseTime"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierQueryInterval"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierAdminAddressType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierAdminAddress"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierAdminVersion"))
)
if mibBuilder.loadTexts:
    cisIgmpQuerierConfigExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIgmpQuerierConfigExtGroup.setDescription("A collection of object(s) providing configuration of Querier parameters for VLANs in the system.")

cisRobustnessConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 33)
)
cisRobustnessConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisRobustnessVariable"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanRobustnessVariable"))
)
if mibBuilder.loadTexts:
    cisRobustnessConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisRobustnessConfigGroup.setDescription("A collection of object(s) providing configuration of Robustness parameter for IGMP Snooping.")

cisTimeToLiveConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 34)
)
cisTimeToLiveConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisTimeToLiveCheckEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanTimeToLiveCheckEnabled"))
)
if mibBuilder.loadTexts:
    cisTimeToLiveConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisTimeToLiveConfigGroup.setDescription("A collection of object(s) providing configuration of Time-To-Leave for IGMP Snooping.")

cisRouterAlertConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 35)
)
cisRouterAlertConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisRouterAlertCheckEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanRouterAlertCheckEnabled"))
)
if mibBuilder.loadTexts:
    cisRouterAlertConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisRouterAlertConfigGroup.setDescription("A collection of object(s) providing configuration of Router-Alert for IGMP Snooping.")

cisVlanExplicitTrackingCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 36)
)
cisVlanExplicitTrackingCfgGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisVlanExplicitTrackingEnabled"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanExplicitTrackingLimit"))
)
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanExplicitTrackingCfgGroup.setDescription("A collection of object(s) providing configuration of Explicit Tracking feature on VLANs for IGMP Snooping.")

cisIfLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 37)
)
cisIfLimitGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitMax"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitExcludeAccessGrp"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitStorageType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitRowStatus"))
)
if mibBuilder.loadTexts:
    cisIfLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitGroup.setDescription("A collection of object(s) providing IGMP Snooping Limit filter configuration and information.")

cisIfLimitTotalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 38)
)
cisIfLimitTotalGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitTotalLimitMax"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitTotalExcludeAccessGrp"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitTotalStorageType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitTotalRowStatus"))
)
if mibBuilder.loadTexts:
    cisIfLimitTotalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIfLimitTotalGroup.setDescription("A collection of object(s) providing IGMP Snooping Total Limit filter configuration and information.")

cisIfAccessGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 39)
)
cisIfAccessGroupGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisIfAccessGroupsChannelsAllowed"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfAccessGroupStorageType"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfAccessGroupRowStatus"))
)
if mibBuilder.loadTexts:
    cisIfAccessGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisIfAccessGroupGroup.setDescription("A collection of object(s) providing IGMP Snooping access-group filter configuration and information.")

cisVlanFilterConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 40)
)
cisVlanFilterConfigGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisVlanFilterAccessGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanFilterLimitMax"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanFilterLimitExclAccessGrp"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanFilterMinVersionAllowed"))
)
if mibBuilder.loadTexts:
    cisVlanFilterConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisVlanFilterConfigGroup.setDescription("A collection of object(s) providing VLAN-based filter configuration for IGMP Snooping.")

cisFilterStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 41)
)
cisFilterStatisticsGroup.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisFilterAccessGroupDenied"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFilterLimitDenied"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFilterTotalLimitDenied"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFilterMinVersionDenied"))
)
if mibBuilder.loadTexts:
    cisFilterStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisFilterStatisticsGroup.setDescription("A collection of object(s) providing statistics information about filters applied to IGMP packets.")

cisQuerierGlobalTcnQueryCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 42)
)
cisQuerierGlobalTcnQueryCountGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierTcnQueryCount")
)
if mibBuilder.loadTexts:
    cisQuerierGlobalTcnQueryCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierGlobalTcnQueryCountGroup.setDescription("A collection of object(s) providing global querier TCN query count configuration and information for IGMP Snooping.")

cisQuerierTcnQueryPendingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 2, 43)
)
cisQuerierTcnQueryPendingGroup.setObjects(
    ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierTcnQueryPending")
)
if mibBuilder.loadTexts:
    cisQuerierTcnQueryPendingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisQuerierTcnQueryPendingGroup.setDescription("A collection of object(s) providing information about pending TCN queries for IGMP Snooping.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cisV2Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1, 1)
)
cisV2Compliance.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisSystemGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSystemV2Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisStatsGroup"))
)
if mibBuilder.loadTexts:
    cisV2Compliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cisV2Compliance.setDescription("The compliance statement for device support IGMPv1/v2 Snooping protocol.")

cisV3Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1, 2)
)
cisV3Compliance.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisSystemGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSystemV2Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSystemV3Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisStatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3StatsGroup"))
)
if mibBuilder.loadTexts:
    cisV3Compliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cisV3Compliance.setDescription("The compliance statement for device support IGMPv3 Snooping protocol.")

cisIgmpSnoopingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1, 3)
)
cisIgmpSnoopingMIBCompliance.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisBaseConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalTcnGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalSourceOnlyLearnGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3ConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3InfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig1Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig2Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisStatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3StatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRateLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfConfigGroup"))
)
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance.setDescription("The compliance statement for device supporting IGMP Snooping.This compliance is deprecated and superceded by cisIgmpSnoopingMIBCompliance2.")

cisIgmpSnoopingMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1, 4)
)
cisIgmpSnoopingMIBCompliance2.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisBaseConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalTcnGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3ConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3InfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig1Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig2Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisStatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3StatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastRouterConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMcastGroupInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisL2EntryLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTrackingLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRateLimitGroup2"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanConfigGroup2"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyAgeTimerInSecGroup"))
)
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance2.setDescription("The compliance statement for device supporting IGMP Snooping.")

cisIgmpSnoopingMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 263, 2, 1, 5)
)
cisIgmpSnoopingMIBCompliance3.setObjects(
      *(("CISCO-IGMP-SNOOPING-MIB", "cisBaseConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalTcnGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3ConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisGlobalIgmpV3InfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig1Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisExtConfig2Group"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisStatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisV3StatsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisL2EntryLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTrackingLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRateLimitGroup2"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanConfigGroup2"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisSourceOnlyAgeTimerInSecGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupPortInfoGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastGroupConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisMulticastRouterConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisLeaveQueryConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierGlobalConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIgmpQuerierConfigExtGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanExplicitTrackingCfgGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRobustnessConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisTimeToLiveConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisRouterAlertConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfLimitTotalGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisIfAccessGroupGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisVlanFilterConfigGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisFilterStatisticsGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierGlobalTcnQueryCountGroup"),
        ("CISCO-IGMP-SNOOPING-MIB", "cisQuerierTcnQueryPendingGroup"))
)
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cisIgmpSnoopingMIBCompliance3.setDescription("The compliance statement for device supporting IGMP Snooping.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IGMP-SNOOPING-MIB",
    **{"CisIgmpMode": CisIgmpMode,
       "CisIgmpVersion": CisIgmpVersion,
       "ciscoIgmpSnoopingMIB": ciscoIgmpSnoopingMIB,
       "ciscoIgmpSnoopingNotification": ciscoIgmpSnoopingNotification,
       "ciscoIgmpSnoopingMIBObject": ciscoIgmpSnoopingMIBObject,
       "cisSystemInfo": cisSystemInfo,
       "cisIgmpSnoopingEnabled": cisIgmpSnoopingEnabled,
       "cisV3ProcessEnabledAdminStatus": cisV3ProcessEnabledAdminStatus,
       "cisV3ProcessEnabledOperStatus": cisV3ProcessEnabledOperStatus,
       "cisFastLeaveEnabled": cisFastLeaveEnabled,
       "cisFastBlockEnabled": cisFastBlockEnabled,
       "cisAdminMode": cisAdminMode,
       "cisOperMode": cisOperMode,
       "cisLeaveQueryType": cisLeaveQueryType,
       "cisAddressAliasingMode": cisAddressAliasingMode,
       "cisFallbackTime": cisFallbackTime,
       "cisReportSuppressionEnabled": cisReportSuppressionEnabled,
       "cisTopoChangeFloodQueryCount": cisTopoChangeFloodQueryCount,
       "cisTopoChangeQuerySolicitEnabled": cisTopoChangeQuerySolicitEnabled,
       "cisSourceOnlyLearningEnabled": cisSourceOnlyLearningEnabled,
       "cisSourceOnlyEntryAgeTime": cisSourceOnlyEntryAgeTime,
       "cisV3SnoopingSupport": cisV3SnoopingSupport,
       "cisSourceOnlyEntryAgingTime": cisSourceOnlyEntryAgingTime,
       "cisRobustnessVariable": cisRobustnessVariable,
       "cisLastMemberQueryInterval": cisLastMemberQueryInterval,
       "cisLastMemberQueryCount": cisLastMemberQueryCount,
       "cisTimeToLiveCheckEnabled": cisTimeToLiveCheckEnabled,
       "cisRouterAlertCheckEnabled": cisRouterAlertCheckEnabled,
       "cisStatisticsInfo": cisStatisticsInfo,
       "cisInterfaceStatsTable": cisInterfaceStatsTable,
       "cisInterfaceStatsEntry": cisInterfaceStatsEntry,
       "cisTxGeneralQueries": cisTxGeneralQueries,
       "cisTxGroupSpecificQueries": cisTxGroupSpecificQueries,
       "cisTxReports": cisTxReports,
       "cisTxLeaves": cisTxLeaves,
       "cisRxGeneralQueries": cisRxGeneralQueries,
       "cisRxGroupSpecificQueries": cisRxGroupSpecificQueries,
       "cisRxReports": cisRxReports,
       "cisRxLeaves": cisRxLeaves,
       "cisRxValidPackets": cisRxValidPackets,
       "cisRxInvalidPackets": cisRxInvalidPackets,
       "cisRxOtherPackets": cisRxOtherPackets,
       "cisRxMACGeneralQueries": cisRxMACGeneralQueries,
       "cisRxTopoNotifications": cisRxTopoNotifications,
       "cisV3Allows": cisV3Allows,
       "cisV3Blocks": cisV3Blocks,
       "cisV3IsIncluded": cisV3IsIncluded,
       "cisV3IsExcluded": cisV3IsExcluded,
       "cisV3ToIncluded": cisV3ToIncluded,
       "cisV3ToExcluded": cisV3ToExcluded,
       "cisRateLimitInfo": cisRateLimitInfo,
       "cisGeneralQueryRateLimit": cisGeneralQueryRateLimit,
       "cisDvmrpRateLimit": cisDvmrpRateLimit,
       "cisMospf1RateLimit": cisMospf1RateLimit,
       "cisMospf2RateLimit": cisMospf2RateLimit,
       "cisPimV2RateLimit": cisPimV2RateLimit,
       "cisRateLimit": cisRateLimit,
       "cisVlanConfigInfo": cisVlanConfigInfo,
       "cisVlanConfigTable": cisVlanConfigTable,
       "cisVlanConfigEntry": cisVlanConfigEntry,
       "cisVlanIndex": cisVlanIndex,
       "cisVlanIgmpSnoopingEnabled": cisVlanIgmpSnoopingEnabled,
       "cisVlanFastLeaveEnabled": cisVlanFastLeaveEnabled,
       "cisVlanIgmpSnoopingOperMode": cisVlanIgmpSnoopingOperMode,
       "cisVlanIgmpSnoopingLearningMode": cisVlanIgmpSnoopingLearningMode,
       "cisVlanReportSuppressionEnabled": cisVlanReportSuppressionEnabled,
       "cisVlanLeaveQueryInterval": cisVlanLeaveQueryInterval,
       "cisVlanLastMemberQueryCount": cisVlanLastMemberQueryCount,
       "cisVlanRobustnessVariable": cisVlanRobustnessVariable,
       "cisVlanTimeToLiveCheckEnabled": cisVlanTimeToLiveCheckEnabled,
       "cisVlanRouterAlertCheckEnabled": cisVlanRouterAlertCheckEnabled,
       "cisIgmpQuerierTable": cisIgmpQuerierTable,
       "cisIgmpQuerierEntry": cisIgmpQuerierEntry,
       "cisIgmpQuerierVlanIndex": cisIgmpQuerierVlanIndex,
       "cisIgmpQuerierEnabled": cisIgmpQuerierEnabled,
       "cisIgmpQuerierState": cisIgmpQuerierState,
       "cisIgmpQuerierVersion": cisIgmpQuerierVersion,
       "cisIgmpQuerierAddressType": cisIgmpQuerierAddressType,
       "cisIgmpQuerierAddress": cisIgmpQuerierAddress,
       "cisIgmpQuerierInterface": cisIgmpQuerierInterface,
       "cisIgmpQuerierTcnQueryCount": cisIgmpQuerierTcnQueryCount,
       "cisIgmpQuerierTcnQueryInterval": cisIgmpQuerierTcnQueryInterval,
       "cisIgmpQuerierTimerExpiry": cisIgmpQuerierTimerExpiry,
       "cisIgmpQuerierMaxResponseTime": cisIgmpQuerierMaxResponseTime,
       "cisIgmpQuerierQueryInterval": cisIgmpQuerierQueryInterval,
       "cisIgmpQuerierAdminAddressType": cisIgmpQuerierAdminAddressType,
       "cisIgmpQuerierAdminAddress": cisIgmpQuerierAdminAddress,
       "cisIgmpQuerierAdminVersion": cisIgmpQuerierAdminVersion,
       "cisIgmpQuerierTcnQueryPending": cisIgmpQuerierTcnQueryPending,
       "cisIfConfigInfo": cisIfConfigInfo,
       "cisIfConfigTable": cisIfConfigTable,
       "cisIfConfigEntry": cisIfConfigEntry,
       "cisIfTopoChangeFloodEnabled": cisIfTopoChangeFloodEnabled,
       "cisMulticastRouterInfo": cisMulticastRouterInfo,
       "cisMcastRouterCfgTable": cisMcastRouterCfgTable,
       "cisMcastRouterCfgEntry": cisMcastRouterCfgEntry,
       "cisMcastRouterVlanIndex": cisMcastRouterVlanIndex,
       "cisMcastRouterType": cisMcastRouterType,
       "cisMcastRouterRowStatus": cisMcastRouterRowStatus,
       "cisMcastRouterConfigTable": cisMcastRouterConfigTable,
       "cisMcastRouterConfigEntry": cisMcastRouterConfigEntry,
       "cisMcastRouterConfigVlanIndex": cisMcastRouterConfigVlanIndex,
       "cisMcastRouterConfigRouterType": cisMcastRouterConfigRouterType,
       "cisMcastRouterConfigStorageType": cisMcastRouterConfigStorageType,
       "cisMcastRouterConfigRowStatus": cisMcastRouterConfigRowStatus,
       "cisMulticastGroupInfo": cisMulticastGroupInfo,
       "cisMcastGroupTable": cisMcastGroupTable,
       "cisMcastGroupEntry": cisMcastGroupEntry,
       "cisMcastGroupVlanIndex": cisMcastGroupVlanIndex,
       "cisMcastGroupAddressType": cisMcastGroupAddressType,
       "cisMcastGroupAddress": cisMcastGroupAddress,
       "cisMcastGroupFilterMode": cisMcastGroupFilterMode,
       "cisMcastGroupIgmpVersion": cisMcastGroupIgmpVersion,
       "cisMcastGroupIncludeHostCount": cisMcastGroupIncludeHostCount,
       "cisMcastGroupExcludeHostCount": cisMcastGroupExcludeHostCount,
       "cisMcastGroupPortList": cisMcastGroupPortList,
       "cisMulticastGroupTable": cisMulticastGroupTable,
       "cisMulticastGroupEntry": cisMulticastGroupEntry,
       "cisMulticastGroupVlanIndex": cisMulticastGroupVlanIndex,
       "cisMulticastGroupCeVlanIndex": cisMulticastGroupCeVlanIndex,
       "cisMulticastGroupAddressType": cisMulticastGroupAddressType,
       "cisMulticastGroupAddress": cisMulticastGroupAddress,
       "cisMulticastGroupSourceAddress": cisMulticastGroupSourceAddress,
       "cisMulticastGroupGroupType": cisMulticastGroupGroupType,
       "cisMulticastGroupIgmpVersion": cisMulticastGroupIgmpVersion,
       "cisMulticastGroupSourceUpTime": cisMulticastGroupSourceUpTime,
       "cisMulticastGroupSourceExpires": cisMulticastGroupSourceExpires,
       "cisMulticastGroupInclHostCount": cisMulticastGroupInclHostCount,
       "cisMulticastGroupExclHostCount": cisMulticastGroupExclHostCount,
       "cisMulticastGroupPortListTable": cisMulticastGroupPortListTable,
       "cisMulticastGroupPortListEntry": cisMulticastGroupPortListEntry,
       "cisMulticastGroupPortRangeIndex": cisMulticastGroupPortRangeIndex,
       "cisMulticastGroupPortList": cisMulticastGroupPortList,
       "cisMulticastGroupConfigTable": cisMulticastGroupConfigTable,
       "cisMulticastGroupConfigEntry": cisMulticastGroupConfigEntry,
       "cisMulticastGroupConfVlanIndex": cisMulticastGroupConfVlanIndex,
       "cisMulticastGroupConfCeVlanIndex": cisMulticastGroupConfCeVlanIndex,
       "cisMulticastGroupConfAddressType": cisMulticastGroupConfAddressType,
       "cisMulticastGroupConfAddress": cisMulticastGroupConfAddress,
       "cisMulticastGroupConfSourceAddress": cisMulticastGroupConfSourceAddress,
       "cisMulticastGroupConfPortRange": cisMulticastGroupConfPortRange,
       "cisMulticastGroupConfPortList": cisMulticastGroupConfPortList,
       "cisMulticastGroupConfStorageType": cisMulticastGroupConfStorageType,
       "cisMulticastGroupConfRowStatus": cisMulticastGroupConfRowStatus,
       "cisResourceLimitInfo": cisResourceLimitInfo,
       "cisL2EntryLimit": cisL2EntryLimit,
       "cisEntryTrackingLimit": cisEntryTrackingLimit,
       "cisSourceOnlyPercentageScanLimit": cisSourceOnlyPercentageScanLimit,
       "cisSourceOnlyLearningLimit": cisSourceOnlyLearningLimit,
       "cisQuerierConfigInfo": cisQuerierConfigInfo,
       "cisQuerierEnabled": cisQuerierEnabled,
       "cisQuerierTcnQueryInterval": cisQuerierTcnQueryInterval,
       "cisQuerierTimerExpiry": cisQuerierTimerExpiry,
       "cisQuerierMaxResponseTime": cisQuerierMaxResponseTime,
       "cisQuerierQueryInterval": cisQuerierQueryInterval,
       "cisQuerierAddressType": cisQuerierAddressType,
       "cisQuerierAddress": cisQuerierAddress,
       "cisQuerierVersion": cisQuerierVersion,
       "cisQuerierTcnQueryCount": cisQuerierTcnQueryCount,
       "cisFilteringInfo": cisFilteringInfo,
       "cisIfLimitTable": cisIfLimitTable,
       "cisIfLimitEntry": cisIfLimitEntry,
       "cisIfLimitVlanNumber": cisIfLimitVlanNumber,
       "cisIfLimitMax": cisIfLimitMax,
       "cisIfLimitExcludeAccessGrp": cisIfLimitExcludeAccessGrp,
       "cisIfLimitStorageType": cisIfLimitStorageType,
       "cisIfLimitRowStatus": cisIfLimitRowStatus,
       "cisIfLimitTotalTable": cisIfLimitTotalTable,
       "cisIfLimitTotalEntry": cisIfLimitTotalEntry,
       "cisIfLimitTotalLimitMax": cisIfLimitTotalLimitMax,
       "cisIfLimitTotalExcludeAccessGrp": cisIfLimitTotalExcludeAccessGrp,
       "cisIfLimitTotalStorageType": cisIfLimitTotalStorageType,
       "cisIfLimitTotalRowStatus": cisIfLimitTotalRowStatus,
       "cisIfAccessGroupTable": cisIfAccessGroupTable,
       "cisIfAccessGroupEntry": cisIfAccessGroupEntry,
       "cisIfAccessGroupVlan": cisIfAccessGroupVlan,
       "cisIfAccessGroupsChannelsAllowed": cisIfAccessGroupsChannelsAllowed,
       "cisIfAccessGroupStorageType": cisIfAccessGroupStorageType,
       "cisIfAccessGroupRowStatus": cisIfAccessGroupRowStatus,
       "cisVlanFilterConfigTable": cisVlanFilterConfigTable,
       "cisVlanFilterConfigEntry": cisVlanFilterConfigEntry,
       "cisVlanFilterAccessGroup": cisVlanFilterAccessGroup,
       "cisVlanFilterLimitMax": cisVlanFilterLimitMax,
       "cisVlanFilterLimitExclAccessGrp": cisVlanFilterLimitExclAccessGrp,
       "cisVlanFilterMinVersionAllowed": cisVlanFilterMinVersionAllowed,
       "cisFilterStatsTable": cisFilterStatsTable,
       "cisFilterStatsEntry": cisFilterStatsEntry,
       "cisFilterStatsVlanNumber": cisFilterStatsVlanNumber,
       "cisFilterAccessGroupDenied": cisFilterAccessGroupDenied,
       "cisFilterLimitDenied": cisFilterLimitDenied,
       "cisFilterTotalLimitDenied": cisFilterTotalLimitDenied,
       "cisFilterMinVersionDenied": cisFilterMinVersionDenied,
       "cisExplicitTrackingInfo": cisExplicitTrackingInfo,
       "cisVlanExplicitTrackingTable": cisVlanExplicitTrackingTable,
       "cisVlanExplicitTrackingEntry": cisVlanExplicitTrackingEntry,
       "cisVlanExplicitTrackingEnabled": cisVlanExplicitTrackingEnabled,
       "cisVlanExplicitTrackingLimit": cisVlanExplicitTrackingLimit,
       "cisMIBConformance": cisMIBConformance,
       "cisMIBCompliances": cisMIBCompliances,
       "cisV2Compliance": cisV2Compliance,
       "cisV3Compliance": cisV3Compliance,
       "cisIgmpSnoopingMIBCompliance": cisIgmpSnoopingMIBCompliance,
       "cisIgmpSnoopingMIBCompliance2": cisIgmpSnoopingMIBCompliance2,
       "cisIgmpSnoopingMIBCompliance3": cisIgmpSnoopingMIBCompliance3,
       "cisMIBGroups": cisMIBGroups,
       "cisSystemGroup": cisSystemGroup,
       "cisSystemV2Group": cisSystemV2Group,
       "cisSystemV3Group": cisSystemV3Group,
       "cisStatsGroup": cisStatsGroup,
       "cisV3StatsGroup": cisV3StatsGroup,
       "cisBaseConfigGroup": cisBaseConfigGroup,
       "cisGlobalIgmpV3ConfigGroup": cisGlobalIgmpV3ConfigGroup,
       "cisGlobalIgmpV3InfoGroup": cisGlobalIgmpV3InfoGroup,
       "cisExtConfig1Group": cisExtConfig1Group,
       "cisExtConfig2Group": cisExtConfig2Group,
       "cisGlobalTcnGroup": cisGlobalTcnGroup,
       "cisGlobalSourceOnlyLearnGroup": cisGlobalSourceOnlyLearnGroup,
       "cisRateLimitGroup": cisRateLimitGroup,
       "cisVlanConfigGroup": cisVlanConfigGroup,
       "cisIgmpQuerierConfigGroup": cisIgmpQuerierConfigGroup,
       "cisIgmpQuerierInfoGroup": cisIgmpQuerierInfoGroup,
       "cisMcastRouterConfigGroup": cisMcastRouterConfigGroup,
       "cisMcastGroupInfoGroup": cisMcastGroupInfoGroup,
       "cisIfConfigGroup": cisIfConfigGroup,
       "cisL2EntryLimitGroup": cisL2EntryLimitGroup,
       "cisTrackingLimitGroup": cisTrackingLimitGroup,
       "cisSourceOnlyLimitGroup": cisSourceOnlyLimitGroup,
       "cisRateLimitGroup2": cisRateLimitGroup2,
       "cisVlanConfigGroup2": cisVlanConfigGroup2,
       "cisSourceOnlyAgeTimerInSecGroup": cisSourceOnlyAgeTimerInSecGroup,
       "cisMulticastGroupInfoGroup": cisMulticastGroupInfoGroup,
       "cisMulticastGroupPortInfoGroup": cisMulticastGroupPortInfoGroup,
       "cisMulticastGroupConfigGroup": cisMulticastGroupConfigGroup,
       "cisMulticastRouterConfigGroup": cisMulticastRouterConfigGroup,
       "cisLeaveQueryConfigGroup": cisLeaveQueryConfigGroup,
       "cisQuerierGlobalConfigGroup": cisQuerierGlobalConfigGroup,
       "cisIgmpQuerierConfigExtGroup": cisIgmpQuerierConfigExtGroup,
       "cisRobustnessConfigGroup": cisRobustnessConfigGroup,
       "cisTimeToLiveConfigGroup": cisTimeToLiveConfigGroup,
       "cisRouterAlertConfigGroup": cisRouterAlertConfigGroup,
       "cisVlanExplicitTrackingCfgGroup": cisVlanExplicitTrackingCfgGroup,
       "cisIfLimitGroup": cisIfLimitGroup,
       "cisIfLimitTotalGroup": cisIfLimitTotalGroup,
       "cisIfAccessGroupGroup": cisIfAccessGroupGroup,
       "cisVlanFilterConfigGroup": cisVlanFilterConfigGroup,
       "cisFilterStatisticsGroup": cisFilterStatisticsGroup,
       "cisQuerierGlobalTcnQueryCountGroup": cisQuerierGlobalTcnQueryCountGroup,
       "cisQuerierTcnQueryPendingGroup": cisQuerierTcnQueryPendingGroup}
)
