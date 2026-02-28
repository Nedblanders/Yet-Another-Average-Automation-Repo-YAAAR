# SNMP MIB module (XGCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\XGCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:40:17 2026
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
 experimental,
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
    "experimental",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

xgcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 90)
)
if mibBuilder.loadTexts:
    xgcpMIB.setRevisions(
        ("1999-02-17 00:00",)
    )
if mibBuilder.loadTexts:
    xgcpMIB.setLastUpdated("9902170000Z")
if mibBuilder.loadTexts:
    xgcpMIB.setOrganization("Will submit this new XGCP-MIB to IETF-DRAFT")
if mibBuilder.loadTexts:
    xgcpMIB.setContactInfo(" Dinh D. Nguyen Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 US Phone: +1 408 525 1624 Email: dinhn@cisco.com Rick N. Chen Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 US Phone: +1 408 525 6367 Email: richen@cisco.com")
if mibBuilder.loadTexts:
    xgcpMIB.setDescription("The MIB module for managing XGCP implementations.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_XgcpObjects_ObjectIdentity = ObjectIdentity
xgcpObjects = _XgcpObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1)
)
_XgcpCoreObjects_ObjectIdentity = ObjectIdentity
xgcpCoreObjects = _XgcpCoreObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1, 1)
)
_XgcpInBadVersions_Type = Counter32
_XgcpInBadVersions_Object = MibScalar
xgcpInBadVersions = _XgcpInBadVersions_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 1),
    _XgcpInBadVersions_Type()
)
xgcpInBadVersions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpInBadVersions.setStatus("current")
if mibBuilder.loadTexts:
    xgcpInBadVersions.setUnits("messages")
if mibBuilder.loadTexts:
    xgcpInBadVersions.setDescription("The total number of incoming messages which were delivered to the protocol entity and were for an unsupported protocol version. ")


class _XgcpRequestTimeOut_Type(Integer32):
    """Custom type xgcpRequestTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_XgcpRequestTimeOut_Type.__name__ = "Integer32"
_XgcpRequestTimeOut_Object = MibScalar
xgcpRequestTimeOut = _XgcpRequestTimeOut_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 2),
    _XgcpRequestTimeOut_Type()
)
xgcpRequestTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpRequestTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    xgcpRequestTimeOut.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpRequestTimeOut.setDescription("The request timeout is used to determine the timeout value used for retransmitting unacknowledged message. It is the responsibility of the requesting entity to provide suitable timeouts for all outstanding commands, and to retry commands when timeouts exceeded. The default value of this object is 500 milliseconds. ")


class _XgcpRequestRetries_Type(Integer32):
    """Custom type xgcpRequestRetries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_XgcpRequestRetries_Type.__name__ = "Integer32"
_XgcpRequestRetries_Object = MibScalar
xgcpRequestRetries = _XgcpRequestRetries_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 3),
    _XgcpRequestRetries_Type()
)
xgcpRequestRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    xgcpRequestRetries.setDescription("This object specifies the number of retries for a request that exceeds timeout. It is the responsibility of the requesting entity to provide suitable timeouts for all outstanding commands, and to retry when times out. The default value of this object is 3. ")


class _XgcpAdminStatus_Type(Integer32):
    """Custom type xgcpAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("gracefulDown", 3))
    )


_XgcpAdminStatus_Type.__name__ = "Integer32"
_XgcpAdminStatus_Object = MibScalar
xgcpAdminStatus = _XgcpAdminStatus_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 4),
    _XgcpAdminStatus_Type()
)
xgcpAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    xgcpAdminStatus.setDescription("The desired state of the protocol entity. The possible admin status are: up - bring up protocol entity administratively down - bring down protocol entity adiministratively gracefulDown - gracefully shut down protocol entity administratively. A graceful shutdown indicates that the protocol will be taken out of service after the restart delay timer timeouts or all connections are torn down. When in graceDown, the xgcpOperStatus goes from up to down via shutDownInProgress. If there is no connection or restart delay timer timeouts then xgcpOperStatus moves from shutDownInProgress to down. ")


class _XgcpOperStatus_Type(Integer32):
    """Custom type xgcpOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("shutDownInProgress", 3))
    )


_XgcpOperStatus_Type.__name__ = "Integer32"
_XgcpOperStatus_Object = MibScalar
xgcpOperStatus = _XgcpOperStatus_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 5),
    _XgcpOperStatus_Type()
)
xgcpOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    xgcpOperStatus.setDescription("This object indicates the current operational status of the protocol entity. The possible operating status are: up - protocol up down - protocol down shutDownInProgress - Shut down in progress. The operating status - shutDownInProgress indicates that the Media Gateway is in a transition state from up to down. This state happens when resources are in the process of being cleaned up and new resource can't be allocated. ")
_XgcpUnRecognizedPackets_Type = Counter32
_XgcpUnRecognizedPackets_Object = MibScalar
xgcpUnRecognizedPackets = _XgcpUnRecognizedPackets_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 6),
    _XgcpUnRecognizedPackets_Type()
)
xgcpUnRecognizedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpUnRecognizedPackets.setStatus("current")
if mibBuilder.loadTexts:
    xgcpUnRecognizedPackets.setDescription(" This refers to the count of unrecognized packets since reset. ")
_XgcpMsgStatTable_Object = MibTable
xgcpMsgStatTable = _XgcpMsgStatTable_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 7)
)
if mibBuilder.loadTexts:
    xgcpMsgStatTable.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMsgStatTable.setDescription("This table contains XGCP statistics information since reset. XGCP statistics are kept in this table, with each table entry containing the statistics of XGCP that communicates with a Media Gateway Controller (MGC) at a specific IP address of the MGC. Each table entry is composed of the following information: 1) Messages successfully received/transmitted per IP device 2) Messages failed to be received/transmitted per IP device ")
_XgcpMsgStatEntry_Object = MibTableRow
xgcpMsgStatEntry = _XgcpMsgStatEntry_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 7, 1)
)
xgcpMsgStatEntry.setIndexNames(
    (0, "XGCP-MIB", "xgcpIPAddress"),
)
if mibBuilder.loadTexts:
    xgcpMsgStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMsgStatEntry.setDescription("The row of the xgcpMsgStatTable contains information about XGCP message statistics per IP address of the Media Gateway Controller. An entry is created when a request messge with new IP address is received from Medida Gateway Controller. When the table is full, an entry is deleted if it is LRU (Least Recently Used). ")
_XgcpIPAddress_Type = IpAddress
_XgcpIPAddress_Object = MibTableColumn
xgcpIPAddress = _XgcpIPAddress_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 7, 1, 1),
    _XgcpIPAddress_Type()
)
xgcpIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    xgcpIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    xgcpIPAddress.setDescription(" This object specifies the IP address of the Media Gateway Controller. ")
_XgcpSuccessMessages_Type = Counter32
_XgcpSuccessMessages_Object = MibTableColumn
xgcpSuccessMessages = _XgcpSuccessMessages_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 7, 1, 2),
    _XgcpSuccessMessages_Type()
)
xgcpSuccessMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpSuccessMessages.setStatus("current")
if mibBuilder.loadTexts:
    xgcpSuccessMessages.setDescription("This object specifies the count of successful messages that communicate with the Media Gateway Controller on that IP address. Successful messages apply to both transmit and receive messages. Transmit: Positive ACK is received from the Media Gateway Controller Receive: Positive ACK is sent to the Media Gateway Controller. This implies that the format of the message is correct and the request can be fulfilled. ")
_XgcpFailMessages_Type = Counter32
_XgcpFailMessages_Object = MibTableColumn
xgcpFailMessages = _XgcpFailMessages_Object(
    (1, 3, 6, 1, 3, 90, 1, 1, 7, 1, 3),
    _XgcpFailMessages_Type()
)
xgcpFailMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpFailMessages.setStatus("current")
if mibBuilder.loadTexts:
    xgcpFailMessages.setDescription("This object specifies the count of failed messages that communicate with the Media Gateway Controller on that IP address. Failed messages apply to both transmit and receive messages. Transmit: Either NAK is received from the MGC or message times out waiting for ACK. Receive: Format of the received message is bad or the request can not be fulfilled. ")
_XgcpExtensionObjects_ObjectIdentity = ObjectIdentity
xgcpExtensionObjects = _XgcpExtensionObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1, 2)
)


class _XgcpRestartInProgressMWD_Type(Integer32):
    """Custom type xgcpRestartInProgressMWD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600000),
    )


_XgcpRestartInProgressMWD_Type.__name__ = "Integer32"
_XgcpRestartInProgressMWD_Object = MibScalar
xgcpRestartInProgressMWD = _XgcpRestartInProgressMWD_Object(
    (1, 3, 6, 1, 3, 90, 1, 2, 1),
    _XgcpRestartInProgressMWD_Type()
)
xgcpRestartInProgressMWD.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpRestartInProgressMWD.setStatus("current")
if mibBuilder.loadTexts:
    xgcpRestartInProgressMWD.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpRestartInProgressMWD.setReference(" Media Gateway Control Protocol (MGCP), version 0.1 draft, Feb 1, 1999 : Section 4.3.4 ")
if mibBuilder.loadTexts:
    xgcpRestartInProgressMWD.setDescription("The maximum waiting delay (MWD) timeout value is used for the Media Gateway to send the Restart In Progress to the Media Gateway Controller. The default value of this object is chosen in an implementation-dependent manner by the MGCP functionality based on the call volume of the system. ")


class _XgcpRestartDelay_Type(Integer32):
    """Custom type xgcpRestartDelay based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_XgcpRestartDelay_Type.__name__ = "Integer32"
_XgcpRestartDelay_Object = MibScalar
xgcpRestartDelay = _XgcpRestartDelay_Object(
    (1, 3, 6, 1, 3, 90, 1, 2, 2),
    _XgcpRestartDelay_Type()
)
xgcpRestartDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpRestartDelay.setStatus("current")
if mibBuilder.loadTexts:
    xgcpRestartDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    xgcpRestartDelay.setReference(" Media Gateway Control Protocol (MGCP), version 0.1 draft, Feb 1, 1999 : Section 4.3.4 ")
if mibBuilder.loadTexts:
    xgcpRestartDelay.setDescription("This object specifies the Restart Delay Timeout for the restart process. The purpose of setting the restart timer before sending the Restart In Progress notification to the media gateway controller is to avoid the network congestion during the critical period of service restoration. The default value of this object is 0. ")
_XgcpPackageObjects_ObjectIdentity = ObjectIdentity
xgcpPackageObjects = _XgcpPackageObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1, 3)
)
_XgcpCapabilityPackageTable_Object = MibTable
xgcpCapabilityPackageTable = _XgcpCapabilityPackageTable_Object(
    (1, 3, 6, 1, 3, 90, 1, 3, 1)
)
if mibBuilder.loadTexts:
    xgcpCapabilityPackageTable.setStatus("current")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageTable.setDescription("This table contains XGCP capability packages. The Capability Package table - This table is used to specify the availability of the packages. The Capabality Package Name is used as the index for the table. Each entry contains a CapabilityPackageEnable object. It is used to enable/disable a package on the Media Gateway. ")
_XgcpCapabilityPackageEntry_Object = MibTableRow
xgcpCapabilityPackageEntry = _XgcpCapabilityPackageEntry_Object(
    (1, 3, 6, 1, 3, 90, 1, 3, 1, 1)
)
xgcpCapabilityPackageEntry.setIndexNames(
    (1, "XGCP-MIB", "xgcpCapabilityPackageName"),
)
if mibBuilder.loadTexts:
    xgcpCapabilityPackageEntry.setStatus("current")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageEntry.setDescription("The entry specifies the availability of the XGCP package. Each entry is created when the MGCP software detects a new package. The entry goes away only if the package is removed. ")


class _XgcpCapabilityPackageName_Type(DisplayString):
    """Custom type xgcpCapabilityPackageName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_XgcpCapabilityPackageName_Type.__name__ = "DisplayString"
_XgcpCapabilityPackageName_Object = MibTableColumn
xgcpCapabilityPackageName = _XgcpCapabilityPackageName_Object(
    (1, 3, 6, 1, 3, 90, 1, 3, 1, 1, 1),
    _XgcpCapabilityPackageName_Type()
)
xgcpCapabilityPackageName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageName.setStatus("current")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageName.setReference(" Media Gateway Control Protocol (MGCP), version 0.1 draft, Feb 1, 1999 : Section 6.1 ")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageName.setDescription(" This object specifies the Name of the Capability Package. The list of basic packages includes the following: _________________________________________ | Package | name | |______________________________|_________| | Generic Media Package | G | | DTMF package | D | | MF Package | M | | Trunk Package | T | | Line Package | L | | Handset Package | H | | RTP Package | R | | Netwark Access Server Package| N | | Announcement Server Package | A | | Script Package | S | |______________________________|_________| ")


class _XgcpCapabilityPackageEnable_Type(TruthValue):
    """Custom type xgcpCapabilityPackageEnable based on TruthValue"""
    defaultValue = 1


_XgcpCapabilityPackageEnable_Type.__name__ = "TruthValue"
_XgcpCapabilityPackageEnable_Object = MibTableColumn
xgcpCapabilityPackageEnable = _XgcpCapabilityPackageEnable_Object(
    (1, 3, 6, 1, 3, 90, 1, 3, 1, 1, 2),
    _XgcpCapabilityPackageEnable_Type()
)
xgcpCapabilityPackageEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageEnable.setStatus("current")
if mibBuilder.loadTexts:
    xgcpCapabilityPackageEnable.setDescription(" This object eables/disables the Package Capability ")


class _XgcpDefaultPackage_Type(DisplayString):
    """Custom type xgcpDefaultPackage based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_XgcpDefaultPackage_Type.__name__ = "DisplayString"
_XgcpDefaultPackage_Object = MibScalar
xgcpDefaultPackage = _XgcpDefaultPackage_Object(
    (1, 3, 6, 1, 3, 90, 1, 3, 2),
    _XgcpDefaultPackage_Type()
)
xgcpDefaultPackage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpDefaultPackage.setStatus("current")
if mibBuilder.loadTexts:
    xgcpDefaultPackage.setReference(" Media Gateway Control Protocol (MGCP), version 0.1 draft, Feb 1, 1998 : Section 2.1.6 ")
if mibBuilder.loadTexts:
    xgcpDefaultPackage.setDescription(" This object contains the default package name for the MGCP/SGCP protocol and it should have the same value as xgcpCapabilityPackageName. ")
_XgcpVoiceQualityObjects_ObjectIdentity = ObjectIdentity
xgcpVoiceQualityObjects = _XgcpVoiceQualityObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1, 4)
)


class _XgcpLowerBoundForPacketLoss_Type(Integer32):
    """Custom type xgcpLowerBoundForPacketLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3000),
    )


_XgcpLowerBoundForPacketLoss_Type.__name__ = "Integer32"
_XgcpLowerBoundForPacketLoss_Object = MibScalar
xgcpLowerBoundForPacketLoss = _XgcpLowerBoundForPacketLoss_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 1),
    _XgcpLowerBoundForPacketLoss_Type()
)
xgcpLowerBoundForPacketLoss.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpLowerBoundForPacketLoss.setStatus("current")
if mibBuilder.loadTexts:
    xgcpLowerBoundForPacketLoss.setDescription("This object specifies the lower bound for voice quality packet loss per 100,000 packets. Voice quality packet loss may happen due to network congestion or due to network overload. When packet loss(number of packet per 100,000) is high enough to reach lower bound(e.g. 1500) and then higher bound(e.g. 2500) the first time, a MGCP/SGCP Notify message is sent to the Media Gateway Controller. Subsequent hits of the higher bound results in a MGCP/SGCP Notify message being sent to the Media Gateway Controller only after the lower bound is hit. | Ntfy | Ntfy Ntfy | Ntfy | | | v | | v v * * v + * * * * * * * * <--- higher bound | * * * * * * * * * + * * * * * <---- lower bound | * * | * * |* +------------------------------------ The default value of this object is 1000. ")


class _XgcpHigherBoundForPacketLoss_Type(Integer32):
    """Custom type xgcpHigherBoundForPacketLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5000, 25000),
    )


_XgcpHigherBoundForPacketLoss_Type.__name__ = "Integer32"
_XgcpHigherBoundForPacketLoss_Object = MibScalar
xgcpHigherBoundForPacketLoss = _XgcpHigherBoundForPacketLoss_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 2),
    _XgcpHigherBoundForPacketLoss_Type()
)
xgcpHigherBoundForPacketLoss.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpHigherBoundForPacketLoss.setStatus("current")
if mibBuilder.loadTexts:
    xgcpHigherBoundForPacketLoss.setDescription("This object specifies the higher bound for voice quality packet loss per 100,000 packets. Voice quality packet loss may happen due to network congestion or due to network overload. The default value of this object is 10,000. ")


class _XgcpLowerBoundForJitter_Type(Integer32):
    """Custom type xgcpLowerBoundForJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 60),
    )


_XgcpLowerBoundForJitter_Type.__name__ = "Integer32"
_XgcpLowerBoundForJitter_Object = MibScalar
xgcpLowerBoundForJitter = _XgcpLowerBoundForJitter_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 3),
    _XgcpLowerBoundForJitter_Type()
)
xgcpLowerBoundForJitter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpLowerBoundForJitter.setStatus("current")
if mibBuilder.loadTexts:
    xgcpLowerBoundForJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpLowerBoundForJitter.setDescription("This object is the lower bound for Quality Alert for Jitter. Jitter is an estimate of the statistical variance of the RTP data packet interval-rival time measured in milliseconds and expressed as an unsigned integer. When jitter(milliseconds) is long enough to reach lower bound(e.g.30 ) and then higher bound(e.g. 150) the first time, a MGCP/SGCP Notify message is sent to the Media Gateway Controller. Subsequent hits of the higher bound results in a MGCP/SGCP Notify message being sent to the Media Gateway Controller only after the lower bound is hit. The default value of this object is 30. ")


class _XgcpHigherBoundForJitter_Type(Integer32):
    """Custom type xgcpHigherBoundForJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 200),
    )


_XgcpHigherBoundForJitter_Type.__name__ = "Integer32"
_XgcpHigherBoundForJitter_Object = MibScalar
xgcpHigherBoundForJitter = _XgcpHigherBoundForJitter_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 4),
    _XgcpHigherBoundForJitter_Type()
)
xgcpHigherBoundForJitter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpHigherBoundForJitter.setStatus("current")
if mibBuilder.loadTexts:
    xgcpHigherBoundForJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpHigherBoundForJitter.setDescription("This object is the higher bound for Quality Alert for Jitter. Jitter is an estimate of the statistical variance of the RTP data packet interval-rival time measured in milliseconds and expressed as an unsigned integer. The default value of this object is 150. ")


class _XgcpLowerBoundForLatency_Type(Integer32):
    """Custom type xgcpLowerBoundForLatency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(125, 200),
    )


_XgcpLowerBoundForLatency_Type.__name__ = "Integer32"
_XgcpLowerBoundForLatency_Object = MibScalar
xgcpLowerBoundForLatency = _XgcpLowerBoundForLatency_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 5),
    _XgcpLowerBoundForLatency_Type()
)
xgcpLowerBoundForLatency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpLowerBoundForLatency.setStatus("current")
if mibBuilder.loadTexts:
    xgcpLowerBoundForLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpLowerBoundForLatency.setDescription("This object is the higher bound for Quality Alert for latency. QA latency is an estimate of the network delay, expressed in milliseconds. This is the average value of the difference between the Network Time Protocol (NTP) timestamp indicated by the senders of the RTCP messages and the NTP timestamp of the receivers, measured when these messages are received. When latency (milliseconds) is long enough to reach lower bound (e.g.150 ) and then higher bound(e.g. 300) the first time, a MGCP/SGCP Notify message is sent to the Media Gateway Controller. Subsequent hits of the higher bound results in a MGCP/SGCP Notify message being sent to the Media Gateway Controller only after the lower bound is hit. The default value of this object is 150. ")


class _XgcpHigherBoundForLatency_Type(Integer32):
    """Custom type xgcpHigherBoundForLatency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 400),
    )


_XgcpHigherBoundForLatency_Type.__name__ = "Integer32"
_XgcpHigherBoundForLatency_Object = MibScalar
xgcpHigherBoundForLatency = _XgcpHigherBoundForLatency_Object(
    (1, 3, 6, 1, 3, 90, 1, 4, 6),
    _XgcpHigherBoundForLatency_Type()
)
xgcpHigherBoundForLatency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpHigherBoundForLatency.setStatus("current")
if mibBuilder.loadTexts:
    xgcpHigherBoundForLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    xgcpHigherBoundForLatency.setDescription("This object is the higher bound for Quality Alert for latency. QA latency is an estimate of the network delay, expressed in milliseconds. This is the average value of the difference between the NTP timestamp indicated by the senders of the RTCP messages and the NTP timestamp of the receivers, measured when these messages are received. The default value of this object is 300. ")
_XgcpDefaultMGCObjects_ObjectIdentity = ObjectIdentity
xgcpDefaultMGCObjects = _XgcpDefaultMGCObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 1, 5)
)


class _XgcpMGCCfgAddress_Type(DisplayString):
    """Custom type xgcpMGCCfgAddress based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_XgcpMGCCfgAddress_Type.__name__ = "DisplayString"
_XgcpMGCCfgAddress_Object = MibScalar
xgcpMGCCfgAddress = _XgcpMGCCfgAddress_Object(
    (1, 3, 6, 1, 3, 90, 1, 5, 1),
    _XgcpMGCCfgAddress_Type()
)
xgcpMGCCfgAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpMGCCfgAddress.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMGCCfgAddress.setDescription("This object is used to configure either the domain name or the IP address of the Default Media Gateway Controller in standard dot notation. The complete address of a default MGC is cmposed of IP address/Domain Name and UDP port. xgcpMGCCfgaddress specifies address of the default Media Gateway Controller to which RSIP(RestartInProgress) message is sent whenever system starts up or line goes up. If DNS name is entered and the IP address is found, MG will send RSIP to the desired MGC. If no IP address is found or no such DNS name exists, no RSIP will be sent. If IP address is entered, MG will send RSIP to that address. If there is no response, it could be that the network is down or user misconfigures the address (IP address, Domain Name or UDP port number) ")


class _XgcpMGCCfgUDPPort_Type(Integer32):
    """Custom type xgcpMGCCfgUDPPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 65535),
    )


_XgcpMGCCfgUDPPort_Type.__name__ = "Integer32"
_XgcpMGCCfgUDPPort_Object = MibScalar
xgcpMGCCfgUDPPort = _XgcpMGCCfgUDPPort_Object(
    (1, 3, 6, 1, 3, 90, 1, 5, 2),
    _XgcpMGCCfgUDPPort_Type()
)
xgcpMGCCfgUDPPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xgcpMGCCfgUDPPort.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMGCCfgUDPPort.setDescription("This object is used to configure the UDP port of the Media Gateway Controller. The UDP port is used together with xgcpMGCCfgAddress to specify the destination address of the default Media Gateway Controller to which RSIP message is sent when system starts up or line goes up. ")


class _XgcpMGCCfgConnStatus_Type(Integer32):
    """Custom type xgcpMGCCfgConnStatus based on Integer32"""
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
        *(("unknown", 1),
          ("connected", 2),
          ("connecting", 3),
          ("unknownName", 4),
          ("noResponse", 5))
    )


_XgcpMGCCfgConnStatus_Type.__name__ = "Integer32"
_XgcpMGCCfgConnStatus_Object = MibScalar
xgcpMGCCfgConnStatus = _XgcpMGCCfgConnStatus_Object(
    (1, 3, 6, 1, 3, 90, 1, 5, 3),
    _XgcpMGCCfgConnStatus_Type()
)
xgcpMGCCfgConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpMGCCfgConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMGCCfgConnStatus.setDescription("This object is used to specify the connection status of the Default Media Gateway Controller. When sending RSIP to default Media Gateway Controller, there could be the following status: unknown - undefined stauts. connected - RSIP sent and response to it is received. connecting - RSIP is sent and waiting for response. unknownName - no domain name/ip address is found when checking the DNS for the domain name entered in xgcpMGCCfgAddress. No RSIP message is sent. noResponse - timeout on RSIP message. The possible casues for no response on RSIP message: 1) Address(IP Address/Domain Name and UDP) for the default MGC is correct but MGC in not up or network is down. 2) MGC is up but at a different address (IP Address/ Domain Name) 3) MGC is up and at the same address(IP address/ Domain Name) but wrong UDP port. 4) MGC is down and address is wrong. ")
_XgcpMGCCfgTimeStamp_Type = TimeStamp
_XgcpMGCCfgTimeStamp_Object = MibScalar
xgcpMGCCfgTimeStamp = _XgcpMGCCfgTimeStamp_Object(
    (1, 3, 6, 1, 3, 90, 1, 5, 4),
    _XgcpMGCCfgTimeStamp_Type()
)
xgcpMGCCfgTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xgcpMGCCfgTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    xgcpMGCCfgTimeStamp.setDescription("This object contains the time stamp of state transition of xgcpMGCCfgConnStatus. ")
_XgcpNotificationPrefix_ObjectIdentity = ObjectIdentity
xgcpNotificationPrefix = _XgcpNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 2)
)
_XgcpNotifications_ObjectIdentity = ObjectIdentity
xgcpNotifications = _XgcpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 2, 0)
)
_XgcpMIBConformance_ObjectIdentity = ObjectIdentity
xgcpMIBConformance = _XgcpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 3)
)
_XgcpMIBCompliances_ObjectIdentity = ObjectIdentity
xgcpMIBCompliances = _XgcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 3, 1)
)
_XgcpMIBGroups_ObjectIdentity = ObjectIdentity
xgcpMIBGroups = _XgcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 90, 3, 2)
)

# Managed Objects groups

xgcpCoreGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 90, 3, 2, 1)
)
xgcpCoreGroup.setObjects(
      *(("XGCP-MIB", "xgcpInBadVersions"),
        ("XGCP-MIB", "xgcpRequestTimeOut"),
        ("XGCP-MIB", "xgcpRequestRetries"),
        ("XGCP-MIB", "xgcpAdminStatus"),
        ("XGCP-MIB", "xgcpOperStatus"),
        ("XGCP-MIB", "xgcpUnRecognizedPackets"),
        ("XGCP-MIB", "xgcpSuccessMessages"),
        ("XGCP-MIB", "xgcpFailMessages"))
)
if mibBuilder.loadTexts:
    xgcpCoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    xgcpCoreGroup.setDescription("This group contains core objects for SGCP/MGCP on the Media Gateway Controller and the Media Gateway. ")

xgcpExtensionGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 90, 3, 2, 2)
)
xgcpExtensionGroup.setObjects(
      *(("XGCP-MIB", "xgcpRestartInProgressMWD"),
        ("XGCP-MIB", "xgcpRestartDelay"))
)
if mibBuilder.loadTexts:
    xgcpExtensionGroup.setStatus("current")
if mibBuilder.loadTexts:
    xgcpExtensionGroup.setDescription("This group contains extension objects for MGCP on the Media Gateway. ")

xgcpPackageGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 90, 3, 2, 3)
)
xgcpPackageGroup.setObjects(
      *(("XGCP-MIB", "xgcpCapabilityPackageEnable"),
        ("XGCP-MIB", "xgcpDefaultPackage"))
)
if mibBuilder.loadTexts:
    xgcpPackageGroup.setStatus("current")
if mibBuilder.loadTexts:
    xgcpPackageGroup.setDescription("This group contains package objects for MGCP on the Media Gateway or the Media Gateway Controller. ")

xgcpVoiceQualityGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 90, 3, 2, 4)
)
xgcpVoiceQualityGroup.setObjects(
      *(("XGCP-MIB", "xgcpLowerBoundForPacketLoss"),
        ("XGCP-MIB", "xgcpHigherBoundForPacketLoss"),
        ("XGCP-MIB", "xgcpLowerBoundForJitter"),
        ("XGCP-MIB", "xgcpHigherBoundForJitter"),
        ("XGCP-MIB", "xgcpLowerBoundForLatency"),
        ("XGCP-MIB", "xgcpHigherBoundForLatency"))
)
if mibBuilder.loadTexts:
    xgcpVoiceQualityGroup.setStatus("current")
if mibBuilder.loadTexts:
    xgcpVoiceQualityGroup.setDescription("This group contains voice quality objects for the Media Gateway .")

xgcpDefaultMGCGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 90, 3, 2, 5)
)
xgcpDefaultMGCGroup.setObjects(
      *(("XGCP-MIB", "xgcpMGCCfgAddress"),
        ("XGCP-MIB", "xgcpMGCCfgUDPPort"),
        ("XGCP-MIB", "xgcpMGCCfgConnStatus"),
        ("XGCP-MIB", "xgcpMGCCfgTimeStamp"))
)
if mibBuilder.loadTexts:
    xgcpDefaultMGCGroup.setStatus("current")
if mibBuilder.loadTexts:
    xgcpDefaultMGCGroup.setDescription("This group contains address objects for default Media Gateway Controller. ")


# Notification objects

xgcpUpDownNotification = NotificationType(
    (1, 3, 6, 1, 3, 90, 2, 0, 1)
)
xgcpUpDownNotification.setObjects(
    ("XGCP-MIB", "xgcpOperStatus")
)
if mibBuilder.loadTexts:
    xgcpUpDownNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    xgcpUpDownNotification.setDescription("This notification is sent when the protocol status changes between up and down. The following information is returned: xgcpOperStatus -> Current operational status of XGCP ")


# Notifications groups


# Agent capabilities


# Module compliance

xgcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 90, 3, 1, 1)
)
xgcpMIBCompliance.setObjects(
      *(("XGCP-MIB", "xgcpCoreGroup"),
        ("XGCP-MIB", "xgcpExtensionGroup"),
        ("XGCP-MIB", "xgcpPackageGroup"),
        ("XGCP-MIB", "xgcpVoiceQualityGroup"),
        ("XGCP-MIB", "xgcpDefaultMGCGroup"))
)
if mibBuilder.loadTexts:
    xgcpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    xgcpMIBCompliance.setDescription("The compliance statement for the SNMPv2 entities which implement XGCP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "XGCP-MIB",
    **{"xgcpMIB": xgcpMIB,
       "xgcpObjects": xgcpObjects,
       "xgcpCoreObjects": xgcpCoreObjects,
       "xgcpInBadVersions": xgcpInBadVersions,
       "xgcpRequestTimeOut": xgcpRequestTimeOut,
       "xgcpRequestRetries": xgcpRequestRetries,
       "xgcpAdminStatus": xgcpAdminStatus,
       "xgcpOperStatus": xgcpOperStatus,
       "xgcpUnRecognizedPackets": xgcpUnRecognizedPackets,
       "xgcpMsgStatTable": xgcpMsgStatTable,
       "xgcpMsgStatEntry": xgcpMsgStatEntry,
       "xgcpIPAddress": xgcpIPAddress,
       "xgcpSuccessMessages": xgcpSuccessMessages,
       "xgcpFailMessages": xgcpFailMessages,
       "xgcpExtensionObjects": xgcpExtensionObjects,
       "xgcpRestartInProgressMWD": xgcpRestartInProgressMWD,
       "xgcpRestartDelay": xgcpRestartDelay,
       "xgcpPackageObjects": xgcpPackageObjects,
       "xgcpCapabilityPackageTable": xgcpCapabilityPackageTable,
       "xgcpCapabilityPackageEntry": xgcpCapabilityPackageEntry,
       "xgcpCapabilityPackageName": xgcpCapabilityPackageName,
       "xgcpCapabilityPackageEnable": xgcpCapabilityPackageEnable,
       "xgcpDefaultPackage": xgcpDefaultPackage,
       "xgcpVoiceQualityObjects": xgcpVoiceQualityObjects,
       "xgcpLowerBoundForPacketLoss": xgcpLowerBoundForPacketLoss,
       "xgcpHigherBoundForPacketLoss": xgcpHigherBoundForPacketLoss,
       "xgcpLowerBoundForJitter": xgcpLowerBoundForJitter,
       "xgcpHigherBoundForJitter": xgcpHigherBoundForJitter,
       "xgcpLowerBoundForLatency": xgcpLowerBoundForLatency,
       "xgcpHigherBoundForLatency": xgcpHigherBoundForLatency,
       "xgcpDefaultMGCObjects": xgcpDefaultMGCObjects,
       "xgcpMGCCfgAddress": xgcpMGCCfgAddress,
       "xgcpMGCCfgUDPPort": xgcpMGCCfgUDPPort,
       "xgcpMGCCfgConnStatus": xgcpMGCCfgConnStatus,
       "xgcpMGCCfgTimeStamp": xgcpMGCCfgTimeStamp,
       "xgcpNotificationPrefix": xgcpNotificationPrefix,
       "xgcpNotifications": xgcpNotifications,
       "xgcpUpDownNotification": xgcpUpDownNotification,
       "xgcpMIBConformance": xgcpMIBConformance,
       "xgcpMIBCompliances": xgcpMIBCompliances,
       "xgcpMIBCompliance": xgcpMIBCompliance,
       "xgcpMIBGroups": xgcpMIBGroups,
       "xgcpCoreGroup": xgcpCoreGroup,
       "xgcpExtensionGroup": xgcpExtensionGroup,
       "xgcpPackageGroup": xgcpPackageGroup,
       "xgcpVoiceQualityGroup": xgcpVoiceQualityGroup,
       "xgcpDefaultMGCGroup": xgcpDefaultMGCGroup}
)
