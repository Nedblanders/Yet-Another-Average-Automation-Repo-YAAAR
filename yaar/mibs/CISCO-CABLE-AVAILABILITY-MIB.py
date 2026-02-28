# SNMP MIB module (CISCO-CABLE-AVAILABILITY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-AVAILABILITY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:42 2026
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

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCableAvailabilityMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242)
)
if mibBuilder.loadTexts:
    ciscoCableAvailabilityMIB.setRevisions(
        ("2003-02-20 00:00",
         "2001-11-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableAvailabilityMIB.setLastUpdated("200302200000Z")
if mibBuilder.loadTexts:
    ciscoCableAvailabilityMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableAvailabilityMIB.setContactInfo(" Cisco Systems Customer Service Postal: Cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableAvailabilityMIB.setDescription("This is the MIB module for management of Hot Standby Connection to Connection Protocol (HCCP) features. HCCP is a Cisco proprietary solution for High System Availability for Cable Modem Termination Systems (CMTS). The HCCP protocol is primarily responsible for failure detection and to initiate switchover from one CMTS to another. The CMTS protection is at the RF mac domain level, where protecting and working CMTS cable interfaces operate on the same downstream and upstream frequency. HCCP Terminology: HCCP group: A set of RF MAC interfaces which communicate using HCCP messaging. HCCP member: Each RF MAC interface configured for HCCP. Protect: A member in a HCCP group which acts as the hot standby and protecting other members. Working: The member in a HCCP group that is being protected. Thus a 'HCCP group' consists of 'HCCP members' which are RF MAC interfaces configured to function as 'Protect' or 'Working'. Some RF mac interfaces are configured to form a 'HCCP group' and members within one 'HCCP group' communicate with each other using HCCP messaging. By HCCP messaging, some member acting as 'Protect' or hot standby can detect a failure on the other members which are designated as 'Working' in the same HCCP group. The 'Protect' can then take over traffic on the failed interface. Protection scenarios can be N+1 or 1+1. In the N+1 protection scenario, there is only one CMTS designated for protection of N CMTS. For example in 1+1 : When one linecard fails, the other automatically takes over its traffic. During normal operation, only one linecard forwards traffic, the other linecard stands by and listens to the messages passed from the active one. While in the standby mode, the linecard does not forward traffic. HCCP will automatically switchover to the standby in cases of software failures (crash), linecard insertion/removal, interface shutdowns and cable wiring failures etc. Both Protect and Working are preconfigured on the CMTS and all HCCP configuration must comply with the actual cable plant deployment for correct operation of the HCCP protocol. This MIB includes objects to support the HCCP feature on the CMTS.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCableAvailabilityMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBObjects = _CiscoCableAvailabilityMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1)
)
_CcaHCCPObjects_ObjectIdentity = ObjectIdentity
ccaHCCPObjects = _CcaHCCPObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1)
)


class _CcaHCCPVersion_Type(Integer32):
    """Custom type ccaHCCPVersion based on Integer32"""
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
        *(("others", 1),
          ("version1", 2),
          ("version2", 3),
          ("version3", 4))
    )


_CcaHCCPVersion_Type.__name__ = "Integer32"
_CcaHCCPVersion_Object = MibScalar
ccaHCCPVersion = _CcaHCCPVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 1),
    _CcaHCCPVersion_Type()
)
ccaHCCPVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPVersion.setReference("Data-Over-Cable Service Interface Specifications (DOCSIS) Radio Frequency Interface Specification")
if mibBuilder.loadTexts:
    ccaHCCPVersion.setDescription("The current version of HCCP features. others(1) : Any other HCCP Version other than the following list. version1(2) : HCCP Version 1.0 supports for 1+1 Availability. (1 RF MAC protecting 1 RF MAC without load sharing on the same upstream and downstream frequencies with DOCSIS1.0+ features) version2(3) : HCCP Version 2.0 supports for 1+1 Availability. (1 RF MAC protecting 1 RF MAC without load sharing on the same upstream and downstream frequencies with DOCSIS1.1 features) version3(4) : HCCP Version 3.0 supports for N+1 Availability. (1 RF MAC protecting N RF MAC without load sharing on different upstream and downstream frequencies with DOCSIS1.1 features).")
_CcaHCCPGroupTable_Object = MibTable
ccaHCCPGroupTable = _CcaHCCPGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ccaHCCPGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupTable.setDescription("This table contains information of the HCCP groups on the CMTS. A HCCP group consists of a set of Working along with a Protect and each group is identified by a unique group ID number. Only members within a group are allowed to communicate with each other via HCCP messaging. ")
_CcaHCCPGroupEntry_Object = MibTableRow
ccaHCCPGroupEntry = _CcaHCCPGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1)
)
ccaHCCPGroupEntry.setIndexNames(
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupID"),
)
if mibBuilder.loadTexts:
    ccaHCCPGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupEntry.setDescription("A set of attributes of a HCCP group on the CMTS. An entry in this table exists for each configured HCCP group on the CMTS.")


class _CcaHCCPGroupID_Type(Integer32):
    """Custom type ccaHCCPGroupID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CcaHCCPGroupID_Type.__name__ = "Integer32"
_CcaHCCPGroupID_Object = MibTableColumn
ccaHCCPGroupID = _CcaHCCPGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 1),
    _CcaHCCPGroupID_Type()
)
ccaHCCPGroupID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaHCCPGroupID.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupID.setDescription("Identification of the HCCP protection group. Only members of the same group talk to each other via HCCP messaging.")


class _CcaHCCPGroupAuthentication_Type(Integer32):
    """Custom type ccaHCCPGroupAuthentication based on Integer32"""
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
          ("md5", 2),
          ("text", 3))
    )


_CcaHCCPGroupAuthentication_Type.__name__ = "Integer32"
_CcaHCCPGroupAuthentication_Object = MibTableColumn
ccaHCCPGroupAuthentication = _CcaHCCPGroupAuthentication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 2),
    _CcaHCCPGroupAuthentication_Type()
)
ccaHCCPGroupAuthentication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupAuthentication.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupAuthentication.setReference("Rivest, R., 'The MD5 Message-Digest Algorithm', RFC1321, MIT LCS & RSA Data Security, Inc., April 1992.")
if mibBuilder.loadTexts:
    ccaHCCPGroupAuthentication.setDescription("The value of this object specifies the type of authentication method used. none(1) : No authentication is performed on that group. md5(2) : The MD5 Message Digest algorithm. text(3) : Authentication based on a textual string. ")
_CcaHCCPGroupAuthKeyChain_Type = SnmpAdminString
_CcaHCCPGroupAuthKeyChain_Object = MibTableColumn
ccaHCCPGroupAuthKeyChain = _CcaHCCPGroupAuthKeyChain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 3),
    _CcaHCCPGroupAuthKeyChain_Type()
)
ccaHCCPGroupAuthKeyChain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupAuthKeyChain.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupAuthKeyChain.setDescription("This object is the name of a globally configured key chain. It is used to enable authentication and determine the set of keys which may be used on a particular group. If ccaHCCPGroupAuthentication is text(3), it is used as the authentication password. If ccaHCCPGroupAuthentication is md5(2), it is used as the message digest for md5. If a key chain has not been configured, no authentication is performed on that group.")


class _CcaHCCPGroupHelloTime_Type(Integer32):
    """Custom type ccaHCCPGroupHelloTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(333, 5000),
    )


_CcaHCCPGroupHelloTime_Type.__name__ = "Integer32"
_CcaHCCPGroupHelloTime_Object = MibTableColumn
ccaHCCPGroupHelloTime = _CcaHCCPGroupHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 4),
    _CcaHCCPGroupHelloTime_Type()
)
ccaHCCPGroupHelloTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupHelloTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccaHCCPGroupHelloTime.setDescription("Hello time is the interval(in milliseconds) between consecutive HELLO messages. HELLO is a one-way message in HCCP sent from Protect to all Working in the group. It indicates that Protect is ready to receive data and expects HELLO_ACK. HELLO message indicates the existence and state of Protect. Failing to send this message indicates Protect is not in service.")


class _CcaHCCPGroupHoldTime_Type(Integer32):
    """Custom type ccaHCCPGroupHoldTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 25000),
    )


_CcaHCCPGroupHoldTime_Type.__name__ = "Integer32"
_CcaHCCPGroupHoldTime_Object = MibTableColumn
ccaHCCPGroupHoldTime = _CcaHCCPGroupHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 5),
    _CcaHCCPGroupHoldTime_Type()
)
ccaHCCPGroupHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupHoldTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccaHCCPGroupHoldTime.setDescription("Hold time is the interval(in milliseconds) between the time of receiving the last HELLO ACK message and the time to assume that the cable interface is out of service. In the case of Working, it is the interval in milliseconds between the time when the Working receives a HELLO message and the time to assume that Protect has failed. In the case of Protect, it is the interval in milliseconds between the time when the Protect sends last HELLO message without seeing HELLO_ACK and the time to assume that Working has failed. It is carried by HELLO message and is used by Protect and all Working.")
_CcaHCCPGroupRevertEnable_Type = TruthValue
_CcaHCCPGroupRevertEnable_Object = MibTableColumn
ccaHCCPGroupRevertEnable = _CcaHCCPGroupRevertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 6),
    _CcaHCCPGroupRevertEnable_Type()
)
ccaHCCPGroupRevertEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupRevertEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupRevertEnable.setDescription("Enable or disable the Protect to revert switchover after Working is restored to operation. It can be disabled (default) if user wants to perform some tests before revert switching.")
_CcaHCCPGroupProtectIpAddrType_Type = InetAddressType
_CcaHCCPGroupProtectIpAddrType_Object = MibTableColumn
ccaHCCPGroupProtectIpAddrType = _CcaHCCPGroupProtectIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 7),
    _CcaHCCPGroupProtectIpAddrType_Type()
)
ccaHCCPGroupProtectIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupProtectIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupProtectIpAddrType.setDescription("The type of internet address of ccaHCCPGroupProtectIpAddress.")
_CcaHCCPGroupProtectIpAddress_Type = InetAddress
_CcaHCCPGroupProtectIpAddress_Object = MibTableColumn
ccaHCCPGroupProtectIpAddress = _CcaHCCPGroupProtectIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 2, 1, 8),
    _CcaHCCPGroupProtectIpAddress_Type()
)
ccaHCCPGroupProtectIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupProtectIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupProtectIpAddress.setDescription("The IP address of the Protect interface for the group that sends the HELLO message. ")
_CcaHCCPGroupIfTable_Object = MibTable
ccaHCCPGroupIfTable = _CcaHCCPGroupIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ccaHCCPGroupIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfTable.setDescription("This table provides the mapping of the RF MAC interfaces on the CMTS to its functionality in the HCCP group. It indicates if the RF MAC interface has been configured as Protect or as a Working.It provides interface specific configuration and state information as well as statistics.")
_CcaHCCPGroupIfEntry_Object = MibTableRow
ccaHCCPGroupIfEntry = _CcaHCCPGroupIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1)
)
ccaHCCPGroupIfEntry.setIndexNames(
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupID"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccaHCCPGroupIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfEntry.setDescription("A mapping of a RF MAC interface to its configured functionality as Protect or Working. It provides interface specific configuration and state information as well as statistics. Entries in this table exist for each ifEntry with ifType of docsCableUpstream(129).")


class _CcaHCCPGroupIfStatus_Type(Integer32):
    """Custom type ccaHCCPGroupIfStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("protect", 2),
          ("working", 3))
    )


_CcaHCCPGroupIfStatus_Type.__name__ = "Integer32"
_CcaHCCPGroupIfStatus_Object = MibTableColumn
ccaHCCPGroupIfStatus = _CcaHCCPGroupIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 1),
    _CcaHCCPGroupIfStatus_Type()
)
ccaHCCPGroupIfStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfStatus.setDescription("The value of this object identifies if the interface is functioning as Working or Protect in the HCCP group.")


class _CcaHCCPGroupIfRevertTime_Type(Integer32):
    """Custom type ccaHCCPGroupIfRevertTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcaHCCPGroupIfRevertTime_Type.__name__ = "Integer32"
_CcaHCCPGroupIfRevertTime_Object = MibTableColumn
ccaHCCPGroupIfRevertTime = _CcaHCCPGroupIfRevertTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 2),
    _CcaHCCPGroupIfRevertTime_Type()
)
ccaHCCPGroupIfRevertTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfRevertTime.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfRevertTime.setDescription("Revert time used by Working specifies the time interval to wait before automatic revert switching. Within that time interval, manual switchover is allowed to happen.")
_CcaHCCPGroupIfTrackEnable_Type = TruthValue
_CcaHCCPGroupIfTrackEnable_Object = MibTableColumn
ccaHCCPGroupIfTrackEnable = _CcaHCCPGroupIfTrackEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 3),
    _CcaHCCPGroupIfTrackEnable_Type()
)
ccaHCCPGroupIfTrackEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfTrackEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfTrackEnable.setDescription("Enable or disable failover based on interface state. The interface can be any interface on the router, which is monitored by keep alive timer. If it is set to true, ccaHCCPGroupTrackInterfaceTable contains the list of interfaces that are being tracked. By default the current interface is under tracking.")


class _CcaHCCPGroupIfState_Type(Integer32):
    """Custom type ccaHCCPGroupIfState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forwarding", 1),
          ("blocking", 2))
    )


_CcaHCCPGroupIfState_Type.__name__ = "Integer32"
_CcaHCCPGroupIfState_Object = MibTableColumn
ccaHCCPGroupIfState = _CcaHCCPGroupIfState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 4),
    _CcaHCCPGroupIfState_Type()
)
ccaHCCPGroupIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfState.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfState.setDescription("The current state of the HCCP group. The members can either be forwarding traffic or blocking all traffic. ")


class _CcaHCCPGroupIfLastSwitchReason_Type(Integer32):
    """Custom type ccaHCCPGroupIfLastSwitchReason based on Integer32"""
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
        *(("none", 1),
          ("holdTimeExpire", 2),
          ("hwIfDown", 3),
          ("failTest", 4),
          ("failLinkDown", 5),
          ("failBundleDown", 6),
          ("internal", 7))
    )


_CcaHCCPGroupIfLastSwitchReason_Type.__name__ = "Integer32"
_CcaHCCPGroupIfLastSwitchReason_Object = MibTableColumn
ccaHCCPGroupIfLastSwitchReason = _CcaHCCPGroupIfLastSwitchReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 5),
    _CcaHCCPGroupIfLastSwitchReason_Type()
)
ccaHCCPGroupIfLastSwitchReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfLastSwitchReason.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfLastSwitchReason.setDescription("The reason for last switch. none(1) : No switchover has occurred. holdTimeExpire(2) : Occurs when HCCP fails to hear HELLO/HELLO_ACK and the hold time expires. hwIfDown(3) : Occurs when the hardware interface is down. (eg shut/no shut) failTest(3) : Failover was CLI initiated or SNMP initiated through ccaHCCPGroupSwitchNow. failLinkDown(4) : Failure in the cable wiring or a hardware interface. failBundleDown(5) : A bundled interface failure. internal(6) : All other failures . ")
_CcaHCCPGroupIfOnTransitions_Type = Counter32
_CcaHCCPGroupIfOnTransitions_Object = MibTableColumn
ccaHCCPGroupIfOnTransitions = _CcaHCCPGroupIfOnTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 6),
    _CcaHCCPGroupIfOnTransitions_Type()
)
ccaHCCPGroupIfOnTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfOnTransitions.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfOnTransitions.setDescription("Number of times the value of ccaHCCPGroupIfState transitioned from 'blocking' to 'forwarding'.")
_CcaHCCPGroupIfOffTransitions_Type = Counter32
_CcaHCCPGroupIfOffTransitions_Object = MibTableColumn
ccaHCCPGroupIfOffTransitions = _CcaHCCPGroupIfOffTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 3, 1, 7),
    _CcaHCCPGroupIfOffTransitions_Type()
)
ccaHCCPGroupIfOffTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfOffTransitions.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupIfOffTransitions.setDescription("Number of times the value of ccaHCCPGroupIfState transitioned from 'forwarding' to 'blocking'. ")
_CcaHCCPGroupTrackInterfaceTable_Object = MibTable
ccaHCCPGroupTrackInterfaceTable = _CcaHCCPGroupTrackInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackInterfaceTable.setDescription("This table contains the attributes of all the interfaces that are being tracked by this group. The interface can be any interface on the chassis, which is monitored by a keep alive timer.")
_CcaHCCPGroupTrackInterfaceEntry_Object = MibTableRow
ccaHCCPGroupTrackInterfaceEntry = _CcaHCCPGroupTrackInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 4, 1)
)
ccaHCCPGroupTrackInterfaceEntry.setIndexNames(
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupID"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupTrackIfID"),
)
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackInterfaceEntry.setDescription("A set of attributes of an interfaces being tracked within a group. ")


class _CcaHCCPGroupTrackIfID_Type(Integer32):
    """Custom type ccaHCCPGroupTrackIfID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcaHCCPGroupTrackIfID_Type.__name__ = "Integer32"
_CcaHCCPGroupTrackIfID_Object = MibTableColumn
ccaHCCPGroupTrackIfID = _CcaHCCPGroupTrackIfID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 4, 1, 1),
    _CcaHCCPGroupTrackIfID_Type()
)
ccaHCCPGroupTrackIfID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackIfID.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackIfID.setDescription("The value of this object uniquely identifies an interface that is being tracked within this group.")


class _CcaHCCPGroupTrackIfDescr_Type(DisplayString):
    """Custom type ccaHCCPGroupTrackIfDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CcaHCCPGroupTrackIfDescr_Type.__name__ = "DisplayString"
_CcaHCCPGroupTrackIfDescr_Object = MibTableColumn
ccaHCCPGroupTrackIfDescr = _CcaHCCPGroupTrackIfDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 4, 1, 2),
    _CcaHCCPGroupTrackIfDescr_Type()
)
ccaHCCPGroupTrackIfDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackIfDescr.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroupTrackIfDescr.setDescription("A textual string containing information about the interface that is being tracked. This corresponds to the ifDescr of the tracked interface.")
_CcaHCCPMemberTable_Object = MibTable
ccaHCCPMemberTable = _CcaHCCPMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ccaHCCPMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberTable.setDescription("This table contains the attributes of HCCP members. Each RF MAC interface configured for HCCP is called a HCCP member. Entries in this table are created for all members. In the case of Protect, it gives information of all the Working members under it's protection group. In the case of Working, it gives information about itself.")
_CcaHCCPMemberEntry_Object = MibTableRow
ccaHCCPMemberEntry = _CcaHCCPMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1)
)
ccaHCCPMemberEntry.setIndexNames(
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupID"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberID"),
)
if mibBuilder.loadTexts:
    ccaHCCPMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberEntry.setDescription("A configurable attributes of a HCCP member within a group. ")


class _CcaHCCPMemberID_Type(Integer32):
    """Custom type ccaHCCPMemberID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CcaHCCPMemberID_Type.__name__ = "Integer32"
_CcaHCCPMemberID_Object = MibTableColumn
ccaHCCPMemberID = _CcaHCCPMemberID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1, 1),
    _CcaHCCPMemberID_Type()
)
ccaHCCPMemberID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaHCCPMemberID.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberID.setDescription("The value of this object identifies the Working member's ID inside a group. Members within the same group are uniquely identified by this ID. The ID can be reused outside the group.")
_CcaHCCPMemberIpAddrType_Type = InetAddressType
_CcaHCCPMemberIpAddrType_Object = MibTableColumn
ccaHCCPMemberIpAddrType = _CcaHCCPMemberIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1, 2),
    _CcaHCCPMemberIpAddrType_Type()
)
ccaHCCPMemberIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemberIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberIpAddrType.setDescription("The type of internet address of ccaHCCPMemberIpAddress.")
_CcaHCCPMemberIpAddress_Type = InetAddress
_CcaHCCPMemberIpAddress_Object = MibTableColumn
ccaHCCPMemberIpAddress = _CcaHCCPMemberIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1, 3),
    _CcaHCCPMemberIpAddress_Type()
)
ccaHCCPMemberIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemberIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberIpAddress.setDescription("The IP address of the member. If the member functions as Working it represents an IP address on its interface. However in case of Protect, it represents IP address of the Working member that are being protected.")


class _CcaHCCPMemberState_Type(Integer32):
    """Custom type ccaHCCPMemberState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("standby", 2),
          ("nonFunctional", 3))
    )


_CcaHCCPMemberState_Type.__name__ = "Integer32"
_CcaHCCPMemberState_Object = MibTableColumn
ccaHCCPMemberState = _CcaHCCPMemberState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1, 4),
    _CcaHCCPMemberState_Type()
)
ccaHCCPMemberState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemberState.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberState.setDescription("The current status of to this HCCP group member. If the RF MAC interface is Working, this represents the status of the Working member. active(1) : Working member is forwarding traffic. standby(2) : Working member is blocking traffic. If the RF MAC interface is Protect, this represents the Protect status to this member. active(1) : The Protect is taking over and forwarding the traffic from this Working member which is now blocking. standby(2) : The Protect is standby(blocking). This means that Working member is forwarding traffic and thus works fine. nonFunctional(3): This member is disabled.")
_CcaHCCPMemberSwitchNow_Type = TruthValue
_CcaHCCPMemberSwitchNow_Object = MibTableColumn
ccaHCCPMemberSwitchNow = _CcaHCCPMemberSwitchNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 5, 1, 5),
    _CcaHCCPMemberSwitchNow_Type()
)
ccaHCCPMemberSwitchNow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaHCCPMemberSwitchNow.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberSwitchNow.setDescription("This object is used to initiate the switchover. When it is set to true(1) and this interface is Protect, it will cause the switchover to specified Working member. When it is set to true(1), and if this interface is Working, it will cause the switchover to the Protect in it's protection group. Switchover can thus be initiated by either the Protect or the Working. Reading this object will always return false(2).")
_CcaHCCPMemChanSwitchTable_Object = MibTable
ccaHCCPMemChanSwitchTable = _CcaHCCPMemChanSwitchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchTable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchTable.setDescription("This is an adjunct to ccaHCCPMemberTable. It provides information of HCCP member channel switches. It specifies the RF channel switch type, the RF switch over group and the RF switch module. The upconvertor IP addresses can also be retrieved from this table. This table does not exist if no channel switch has been enabled for this member in the group.")
_CcaHCCPMemChanSwitchEntry_Object = MibTableRow
ccaHCCPMemChanSwitchEntry = _CcaHCCPMemChanSwitchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1)
)
ccaHCCPMemChanSwitchEntry.setIndexNames(
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupID"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberID"),
    (0, "CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchID"),
)
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchEntry.setDescription("A set of attributes of the channel switch specifying the channel switch details per member (ccaHCCPMemberID) on an interface (ifType is docsCableMaclayer(127)) of a HCCP group. ")


class _CcaHCCPMemChanSwitchID_Type(Integer32):
    """Custom type ccaHCCPMemChanSwitchID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcaHCCPMemChanSwitchID_Type.__name__ = "Integer32"
_CcaHCCPMemChanSwitchID_Object = MibTableColumn
ccaHCCPMemChanSwitchID = _CcaHCCPMemChanSwitchID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 1),
    _CcaHCCPMemChanSwitchID_Type()
)
ccaHCCPMemChanSwitchID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchID.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchID.setDescription("Uniquely identifies the entry for channel switch for a member. The channel switch is the RF component that allows downstream and upstream channel switching.")


class _CcaHCCPMemChanSwitchType_Type(Integer32):
    """Custom type ccaHCCPMemChanSwitchType based on Integer32"""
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
        *(("others", 1),
          ("ucWavecom", 2),
          ("rfSwitchGrp", 3),
          ("rfSwitchModule", 4))
    )


_CcaHCCPMemChanSwitchType_Type.__name__ = "Integer32"
_CcaHCCPMemChanSwitchType_Object = MibTableColumn
ccaHCCPMemChanSwitchType = _CcaHCCPMemChanSwitchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 2),
    _CcaHCCPMemChanSwitchType_Type()
)
ccaHCCPMemChanSwitchType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchType.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchType.setDescription("Type of the channel switch. others(1) : Any other channel switch which is not in the following list. ucWavecom(2) : Represents the Wavecom upconvertor. rfSwitchGrp(3) : Weinschel channel switch. If ccaHCCPMemChanSwitchModule represents the bitmap of selected modules inside a RF switch chassis. rfSwitchModule(4) : Weinschel channel switch. If ccaHCCPMemChanSwitchModule represents the switch module number inside RF switch chassis.")
_CcaHCCPMemChanSwitchIpAddrType_Type = InetAddressType
_CcaHCCPMemChanSwitchIpAddrType_Object = MibTableColumn
ccaHCCPMemChanSwitchIpAddrType = _CcaHCCPMemChanSwitchIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 3),
    _CcaHCCPMemChanSwitchIpAddrType_Type()
)
ccaHCCPMemChanSwitchIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchIpAddrType.setDescription("The type of internet address of ccaHCCPMemChanSwitchIpAddress.")
_CcaHCCPMemChanSwitchIpAddress_Type = InetAddress
_CcaHCCPMemChanSwitchIpAddress_Object = MibTableColumn
ccaHCCPMemChanSwitchIpAddress = _CcaHCCPMemChanSwitchIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 4),
    _CcaHCCPMemChanSwitchIpAddress_Type()
)
ccaHCCPMemChanSwitchIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchIpAddress.setDescription("The Ipv4 Address of channel switch. It represents the IP address of the upconverter that this Working member connects to if ccaHCCPMemChanSwitchType is ucWavecom(2). It specifies the RF Switch's IP address if ccaHCCPMemChanSwitchType is rfSwitchGrp(3) or rfSwitchModule(4).")


class _CcaHCCPMemChanSwitchModule_Type(Integer32):
    """Custom type ccaHCCPMemChanSwitchModule based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CcaHCCPMemChanSwitchModule_Type.__name__ = "Integer32"
_CcaHCCPMemChanSwitchModule_Object = MibTableColumn
ccaHCCPMemChanSwitchModule = _CcaHCCPMemChanSwitchModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 5),
    _CcaHCCPMemChanSwitchModule_Type()
)
ccaHCCPMemChanSwitchModule.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchModule.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchModule.setDescription("The module number of channel switch for this member . It is the module number on the upconverter that this member connects to if ccaHCCPMemChanSwitchType is ucWavecom(2). It specifies the RF Switch module number inside an RF Switch chassis if ccaHCCPMemChanSwitchType is rfSwitchModule(4). It is the bitmap of selected modules inside a RF Switch chassis if ccaHCCPMemChanSwitchType is rfSwitchGrp(3).")
_CcaHCCPMemChanSwitchProtIpAddrType_Type = InetAddressType
_CcaHCCPMemChanSwitchProtIpAddrType_Object = MibTableColumn
ccaHCCPMemChanSwitchProtIpAddrType = _CcaHCCPMemChanSwitchProtIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 6),
    _CcaHCCPMemChanSwitchProtIpAddrType_Type()
)
ccaHCCPMemChanSwitchProtIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtIpAddrType.setDescription("The type of internet address of ccaHCCPMemChanSwitchProtIpAddr.")
_CcaHCCPMemChanSwitchProtIpAddr_Type = InetAddress
_CcaHCCPMemChanSwitchProtIpAddr_Object = MibTableColumn
ccaHCCPMemChanSwitchProtIpAddr = _CcaHCCPMemChanSwitchProtIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 7),
    _CcaHCCPMemChanSwitchProtIpAddr_Type()
)
ccaHCCPMemChanSwitchProtIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtIpAddr.setDescription("The IP address of the Wavecom upconvertor that is connected to the corresponding Protect for this Working member. This object is meaningful only if ccaHCCPMemChanSwitchType is ucWavecom(2) and has no meaning for other types of switches and is ignored in this case.")


class _CcaHCCPMemChanSwitchProtModule_Type(Integer32):
    """Custom type ccaHCCPMemChanSwitchProtModule based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CcaHCCPMemChanSwitchProtModule_Type.__name__ = "Integer32"
_CcaHCCPMemChanSwitchProtModule_Object = MibTableColumn
ccaHCCPMemChanSwitchProtModule = _CcaHCCPMemChanSwitchProtModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 8),
    _CcaHCCPMemChanSwitchProtModule_Type()
)
ccaHCCPMemChanSwitchProtModule.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtModule.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchProtModule.setDescription("The module number on the Wavecom upconvertor that is connected to the corresponding Protect for this Working member. This object is meaningful only if ccaHCCPMemChanSwitchType is ucWavecom(2).")


class _CcaHCCPMemChanSwitchPosition_Type(Integer32):
    """Custom type ccaHCCPMemChanSwitchPosition based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CcaHCCPMemChanSwitchPosition_Type.__name__ = "Integer32"
_CcaHCCPMemChanSwitchPosition_Object = MibTableColumn
ccaHCCPMemChanSwitchPosition = _CcaHCCPMemChanSwitchPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 9),
    _CcaHCCPMemChanSwitchPosition_Type()
)
ccaHCCPMemChanSwitchPosition.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchPosition.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchPosition.setDescription("The position within a switch module for this Working member. This object is valid for ccaHCCPMemChanSwitchType rfSwitchGrp(3) and rfSwitchModule(4). ")
_CcaHCCPMemChanSwitchSnmpEnable_Type = TruthValue
_CcaHCCPMemChanSwitchSnmpEnable_Object = MibTableColumn
ccaHCCPMemChanSwitchSnmpEnable = _CcaHCCPMemChanSwitchSnmpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 6, 1, 10),
    _CcaHCCPMemChanSwitchSnmpEnable_Type()
)
ccaHCCPMemChanSwitchSnmpEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchSnmpEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemChanSwitchSnmpEnable.setDescription("This object is used to enable SNMP remote control on the Wavecom upconvertor. When it is set to true(1), SNMP remote control is enabled on the upconvertor. When it is set to false(2), SNMP remote control is disabled and front panel manual operation is enabled. This object is meaningful only if ccaHCCPMemChanSwitchType is ucWavecom(2).")


class _CcaHCCPOnOffNotificationEnable_Type(TruthValue):
    """Custom type ccaHCCPOnOffNotificationEnable based on TruthValue"""
    defaultValue = 2


_CcaHCCPOnOffNotificationEnable_Type.__name__ = "TruthValue"
_CcaHCCPOnOffNotificationEnable_Object = MibScalar
ccaHCCPOnOffNotificationEnable = _CcaHCCPOnOffNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 1, 1, 7),
    _CcaHCCPOnOffNotificationEnable_Type()
)
ccaHCCPOnOffNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccaHCCPOnOffNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPOnOffNotificationEnable.setDescription("An indication of whether the ccaHCCPOnNotification and ccaHCCPOffNotification are enabled or disabled.")
_CiscoCableAvailabilityMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBNotificationsPrefix = _CiscoCableAvailabilityMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 2)
)
_CiscoCableAvailabilityMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBNotifications = _CiscoCableAvailabilityMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 2, 0)
)
_CiscoCableAvailabilityMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBConformance = _CiscoCableAvailabilityMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3)
)
_CiscoCableAvailabilityMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBCompliances = _CiscoCableAvailabilityMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 1)
)
_CiscoCableAvailabilityMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableAvailabilityMIBGroups = _CiscoCableAvailabilityMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 2)
)

# Managed Objects groups

ccaHCCPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 2, 1)
)
ccaHCCPGroup.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPVersion"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPOnOffNotificationEnable"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupAuthentication"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupAuthKeyChain"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupHelloTime"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupHoldTime"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupRevertEnable"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupProtectIpAddrType"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupProtectIpAddress"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfRevertTime"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfTrackEnable"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfStatus"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfLastSwitchReason"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfOnTransitions"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfOffTransitions"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupTrackIfDescr"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfState"))
)
if mibBuilder.loadTexts:
    ccaHCCPGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPGroup.setDescription("Group of objects implemented in CMTS providing HCCP group information. ")

ccaHCCPMemberGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 2, 2)
)
ccaHCCPMemberGroup.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberIpAddrType"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberIpAddress"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberState"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberSwitchNow"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchType"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchIpAddrType"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchIpAddress"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchModule"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchProtIpAddrType"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchProtIpAddr"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchProtModule"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchPosition"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemChanSwitchSnmpEnable"))
)
if mibBuilder.loadTexts:
    ccaHCCPMemberGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccaHCCPMemberGroup.setDescription("Group of objects implemented in CMTS providing HCCP member and channel switch information.")


# Notification objects

ccaHCCPOnNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 2, 0, 1)
)
ccaHCCPOnNotification.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfStatus"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfLastSwitchReason"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberState"))
)
if mibBuilder.loadTexts:
    ccaHCCPOnNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccaHCCPOnNotification.setDescription("A notification that is sent when failover occurred and this interface is taking over the traffic from the peer. For example if Protect is taking over a Working member from it's protection group,this notification is sent by the Protect. When Working is restored to operation and is now taking over from the Protect, this notification is sent by Working.")

ccaHCCPOffNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 2, 0, 2)
)
ccaHCCPOffNotification.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfStatus"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroupIfLastSwitchReason"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberState"))
)
if mibBuilder.loadTexts:
    ccaHCCPOffNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccaHCCPOffNotification.setDescription("A notification that is sent when failover occurs and this interface is turning over all traffic to it's peer and is now blocking. For example if Protect is taking over a Working member from it's protection group,this notification is sent by the Working. When Working is restored to operation and is now taking over from the Protect, this notification is sent by Protect.")


# Notifications groups

ccaHCCPNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 2, 3)
)
ccaHCCPNotificationGroup.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPOnNotification"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPOffNotification"))
)
if mibBuilder.loadTexts:
    ccaHCCPNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccaHCCPNotificationGroup.setDescription("The notification which a CISCO-CABLE-AVAILABILITY-MIB entity is required to implement.")


# Agent capabilities


# Module compliance

ciscoCableAvailabilityCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 1, 1)
)
ciscoCableAvailabilityCompliance.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroup"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberGroup"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableAvailabilityCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCableAvailabilityCompliance.setDescription("The compliance statement for CMTS devices that implement the Hot Standby Connection to Connection Protocol. ")

ciscoCableAvailabilityComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 242, 3, 1, 2)
)
ciscoCableAvailabilityComplianceRev1.setObjects(
      *(("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPGroup"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPMemberGroup"),
        ("CISCO-CABLE-AVAILABILITY-MIB", "ccaHCCPNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableAvailabilityComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableAvailabilityComplianceRev1.setDescription("The compliance statement for CMTS devices that implement the Hot Standby Connection to Connection Protocol. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-AVAILABILITY-MIB",
    **{"ciscoCableAvailabilityMIB": ciscoCableAvailabilityMIB,
       "ciscoCableAvailabilityMIBObjects": ciscoCableAvailabilityMIBObjects,
       "ccaHCCPObjects": ccaHCCPObjects,
       "ccaHCCPVersion": ccaHCCPVersion,
       "ccaHCCPGroupTable": ccaHCCPGroupTable,
       "ccaHCCPGroupEntry": ccaHCCPGroupEntry,
       "ccaHCCPGroupID": ccaHCCPGroupID,
       "ccaHCCPGroupAuthentication": ccaHCCPGroupAuthentication,
       "ccaHCCPGroupAuthKeyChain": ccaHCCPGroupAuthKeyChain,
       "ccaHCCPGroupHelloTime": ccaHCCPGroupHelloTime,
       "ccaHCCPGroupHoldTime": ccaHCCPGroupHoldTime,
       "ccaHCCPGroupRevertEnable": ccaHCCPGroupRevertEnable,
       "ccaHCCPGroupProtectIpAddrType": ccaHCCPGroupProtectIpAddrType,
       "ccaHCCPGroupProtectIpAddress": ccaHCCPGroupProtectIpAddress,
       "ccaHCCPGroupIfTable": ccaHCCPGroupIfTable,
       "ccaHCCPGroupIfEntry": ccaHCCPGroupIfEntry,
       "ccaHCCPGroupIfStatus": ccaHCCPGroupIfStatus,
       "ccaHCCPGroupIfRevertTime": ccaHCCPGroupIfRevertTime,
       "ccaHCCPGroupIfTrackEnable": ccaHCCPGroupIfTrackEnable,
       "ccaHCCPGroupIfState": ccaHCCPGroupIfState,
       "ccaHCCPGroupIfLastSwitchReason": ccaHCCPGroupIfLastSwitchReason,
       "ccaHCCPGroupIfOnTransitions": ccaHCCPGroupIfOnTransitions,
       "ccaHCCPGroupIfOffTransitions": ccaHCCPGroupIfOffTransitions,
       "ccaHCCPGroupTrackInterfaceTable": ccaHCCPGroupTrackInterfaceTable,
       "ccaHCCPGroupTrackInterfaceEntry": ccaHCCPGroupTrackInterfaceEntry,
       "ccaHCCPGroupTrackIfID": ccaHCCPGroupTrackIfID,
       "ccaHCCPGroupTrackIfDescr": ccaHCCPGroupTrackIfDescr,
       "ccaHCCPMemberTable": ccaHCCPMemberTable,
       "ccaHCCPMemberEntry": ccaHCCPMemberEntry,
       "ccaHCCPMemberID": ccaHCCPMemberID,
       "ccaHCCPMemberIpAddrType": ccaHCCPMemberIpAddrType,
       "ccaHCCPMemberIpAddress": ccaHCCPMemberIpAddress,
       "ccaHCCPMemberState": ccaHCCPMemberState,
       "ccaHCCPMemberSwitchNow": ccaHCCPMemberSwitchNow,
       "ccaHCCPMemChanSwitchTable": ccaHCCPMemChanSwitchTable,
       "ccaHCCPMemChanSwitchEntry": ccaHCCPMemChanSwitchEntry,
       "ccaHCCPMemChanSwitchID": ccaHCCPMemChanSwitchID,
       "ccaHCCPMemChanSwitchType": ccaHCCPMemChanSwitchType,
       "ccaHCCPMemChanSwitchIpAddrType": ccaHCCPMemChanSwitchIpAddrType,
       "ccaHCCPMemChanSwitchIpAddress": ccaHCCPMemChanSwitchIpAddress,
       "ccaHCCPMemChanSwitchModule": ccaHCCPMemChanSwitchModule,
       "ccaHCCPMemChanSwitchProtIpAddrType": ccaHCCPMemChanSwitchProtIpAddrType,
       "ccaHCCPMemChanSwitchProtIpAddr": ccaHCCPMemChanSwitchProtIpAddr,
       "ccaHCCPMemChanSwitchProtModule": ccaHCCPMemChanSwitchProtModule,
       "ccaHCCPMemChanSwitchPosition": ccaHCCPMemChanSwitchPosition,
       "ccaHCCPMemChanSwitchSnmpEnable": ccaHCCPMemChanSwitchSnmpEnable,
       "ccaHCCPOnOffNotificationEnable": ccaHCCPOnOffNotificationEnable,
       "ciscoCableAvailabilityMIBNotificationsPrefix": ciscoCableAvailabilityMIBNotificationsPrefix,
       "ciscoCableAvailabilityMIBNotifications": ciscoCableAvailabilityMIBNotifications,
       "ccaHCCPOnNotification": ccaHCCPOnNotification,
       "ccaHCCPOffNotification": ccaHCCPOffNotification,
       "ciscoCableAvailabilityMIBConformance": ciscoCableAvailabilityMIBConformance,
       "ciscoCableAvailabilityMIBCompliances": ciscoCableAvailabilityMIBCompliances,
       "ciscoCableAvailabilityCompliance": ciscoCableAvailabilityCompliance,
       "ciscoCableAvailabilityComplianceRev1": ciscoCableAvailabilityComplianceRev1,
       "ciscoCableAvailabilityMIBGroups": ciscoCableAvailabilityMIBGroups,
       "ccaHCCPGroup": ccaHCCPGroup,
       "ccaHCCPMemberGroup": ccaHCCPMemberGroup,
       "ccaHCCPNotificationGroup": ccaHCCPNotificationGroup}
)
