# SNMP MIB module (CISCO-TELEPRESENCE-CALL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TELEPRESENCE-CALL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:05 2026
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

(QosLayer2Cos,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "QosLayer2Cos")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Unsigned64,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned64")

(Dscp,) = mibBuilder.importSymbols(
    "DIFFSERV-DSCP-TC",
    "Dscp")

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
 TextualConvention,
 TruthValue,
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue",
    "VariablePointer")


# MODULE-IDENTITY

ciscoTelepresenceCallMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceCallMIB.setRevisions(
        ("2014-07-24 00:00",
         "2012-11-08 00:00",
         "2012-04-20 00:00",
         "2012-01-11 00:00",
         "2011-05-16 00:00",
         "2011-02-04 00:00",
         "2011-01-31 00:00",
         "2009-10-21 00:00",
         "2008-09-17 00:00",
         "2008-01-23 00:00",
         "2007-12-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceCallMIB.setLastUpdated("201407240000Z")
if mibBuilder.loadTexts:
    ciscoTelepresenceCallMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTelepresenceCallMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: tsbu-snmp-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoTelepresenceCallMIB.setDescription("The MIB module defines the managed objects for Telepresence calls. Telepresence refers to a set of technologies which allow a person to feel as if they were present, to give the appearance that they were present, or to have an effect, at a location other than their true location. Telepresence call is an audio-video call; however, some Telepresence systems also support audio addin call. Different security levels are supported in some Telepresence systems; security level may be specified from call management system. Some Telepresence systems support Telepresence meeting, the agent of the corresponding systems may also support CISCO-TELEPRESENCE-MEETING-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CtpcE164Address(TextualConvention, OctetString):
    status = "current"
    displayHint = "32t"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "A UTF-8 string limited to the character set defined for E.164, '0123456789*#,<quote>'. Note that <quote> represents the double quote which cannot be contained in a SMI description clause."
    if mibBuilder.loadTexts:
        reference = "ITU-T E.164"


class CtpcStreamMediaType(TextualConvention, Integer32):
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
        *(("video", 1),
          ("audio", 2),
          ("content", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention identifies a call stream type. A Telepresence call has two media streams, video and audio while an audio add-in call only has one media stream, audio. video (1) -- Video stream of a call. audio (2) -- Audio stream of a call. content(3)-- Content stream of a call, such as presentation"


class CtpcStreamSourceType(TextualConvention, Integer32):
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
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17)
        )
    )
    namedValues = NamedValues(
        *(("secCodec1", 1),
          ("priCodec", 2),
          ("secCodec2", 3),
          ("auxiliary1", 4),
          ("secLegacy1", 5),
          ("priLegacy", 6),
          ("secLegacy2", 7),
          ("auxiliary2", 8),
          ("center", 9),
          ("left", 10),
          ("right", 11),
          ("legacyCtr", 12),
          ("legacyLeft", 13),
          ("legacyRight", 14),
          ("auxiliary3", 15),
          ("auxiliary4", 16),
          ("other", 17))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention identifies the stream source of a call. secCodec1 (1) -- First secondary CODEC stream priCodec (2) -- Primary CODEC stream secCodec2 (3) -- Second secondary CODEC stream auxiliary1 (4) -- First auxiliary stream like presentation stream. secLegacy1 (5) -- Legacy stream generated by first secondary CODEC for legacy system. priLegacy (6) -- Legacy stream generated by Primary CODEC for legacy system. secLegacy2 (7) -- Legacy stream generated by second secondary CODEC for legacy system. auxiliary2 (8) -- Second auxiliary stream. center (9) -- Center stream. left (10)-- Left stream. right (11)-- Right stream. legacyCtr (12)-- Legacy stream center. legacyLeft (13)-- Legacy stream left. legacyRight (14)-- Legacy stream right. auxiliary3 (15)-- Third auxiliary stream. auxiliary4 (16)-- Forth auxiliary stream. other (17)-- Not in the above list."


class CtpcStateCode(TextualConvention, Integer32):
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
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("noMgmtSysConn", 3),
          ("noDialTone", 4),
          ("invalidNumber", 5),
          ("ringing", 6),
          ("noAnswer", 7),
          ("inProgress", 8),
          ("remoteHold", 9),
          ("shareLineActive", 10),
          ("inLocalConference", 11),
          ("terminatedbyError", 12),
          ("localHold", 13),
          ("terminatedNormally", 14),
          ("answer", 15),
          ("resume", 16),
          ("busy", 17),
          ("pause", 18),
          ("playback", 19),
          ("recording", 20))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies a call state. unknown (1) -- The system does not know what state that the call is in. other (2) -- The call is in a state not listed. noMgmtSysConn (3) -- The call cannot be dialed out due to no call management system connection. It is applicable only if the system is in 'mgmtSys' mode. noDialTone (4) -- The call cannot be dialed out due to no line is available. invalidNumber (5) -- The directory number of the remote party is invalid. ringing (6) -- The call is waiting to be answered. noAnswer (7) -- The call is not answered. inProgress (8) -- The call is in progress. remoteHold (9) -- The call is on hold by remote party. shareLineActive (10) -- The call is being picked up by other share line device. inLocalConference (11) -- The call is in local conference mode. terminatedByError (12) -- The call is terminated because of error. localHold (13) -- The call is on hold by local party. terminatedNormally (14) -- The call is terminated normally. answer (15) -- Answer an incoming call. resume (16) -- Resume a call from local hold. busy (17) -- The call is not answered due to remote busy. pause (18) -- Put the call in pause mode, no video and audio streams will be received. playback (19) -- The call is in playback state. recording (20) -- The call is being recorded."


class CtpcStatMonitoredAttribute(TextualConvention, Integer32):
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
        *(("latency", 1),
          ("jitter", 2),
          ("packetLoss", 3),
          ("authFailurePacket", 4))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the monitoring type for a Telepresence call. latency (1) -- Round trip latency measurement. jitter (2) -- Jitter of incoming and/or outgoing frames. packetLoss (3) -- Percentage of packet loss for the incoming and/or outgoing packets. authFailurePacket (4) -- Number of packets which has Secured Real-Time Protocol (SRTP) or Secured Real-Time Control Protocol (SRTCP) authentication failure."


class CtpcStatMonitoredAttributeUnit(TextualConvention, Integer32):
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
        *(("milliseconds", 1),
          ("micropercent", 2),
          ("packets", 3))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies a Telepresence call monitoring type's measuring unit which is milliseconds, micropercent (10^-6 percent) or number of packets."


class CtpcStatAlarmMode(TextualConvention, Integer32):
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
        *(("risingAlarm", 1),
          ("fallingAlarm", 2),
          ("risingOrFallingAlarm", 3))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the monitoring alarm mode. risingAlarm (1) -- Alarm will be generated if first sample is greater than or equal to rising threshold. fallingAlarm (2) -- Alarm will be generated if first sample is less than or equal to falling threshold. risingOrFallingAlarm (3) -- Alarm will be generated if first sample is greater than or equal to rising threshold or less than or equal to falling threshold."


class CtpcStatThreshCrossedType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("risingThreshold", 1),
          ("fallingThreshold", 2))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the monitoring threshold cross type. risingThreshold (1) -- The sample data has crossed the rising threshold. fallingThreshold (2) -- The sample data has crossed the falling threshold."


class CtpcAttributes(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("interop", 0),
          ("highDefinitionInterop", 1),
          ("webEx", 2),
          ("schedule", 3),
          ("satellite", 4),
          ("t1", 5),
          ("liveDesk", 6))
    )
    if mibBuilder.loadTexts:
        description = "The textual convention identifies the attributes or characteristics of a call. interop (0) -- The call involves at least one interop party. highDefinitionInterop (1) -- The call involves at least one high definition interop party. webEx (2) -- The call involves at least one WebEx party. schedule (3) -- This call is a scheduled call. satellite (4) -- This call is going through satellite connection. t1 (5) -- This call is going through T1 connection. liveDesk (6) -- This call is calling to live desk."


class CtpcRemoteDeviceType(TextualConvention, Integer32):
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
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("audioDevice", 3),
          ("videoLegacyDevice", 4),
          ("highDefinitionLegacyDevice", 5),
          ("singleTelepresence", 6),
          ("tripleTelepresence", 7),
          ("telepresenceMultipointSwitch", 8),
          ("telepresenceRecordingServer", 9),
          ("telepresenceTranscodingDevice", 10))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the remote device type of a call. unknown (1) -- The remote device type is not known. other (2) -- The remote device type is not listed. audioDevice (3) -- Audio device. videoLegacyDevice (4) -- Video device which is sending legacy stream. highDefinitionLegacyDevice (5) -- Video device which is sending high definition legacy stream. singleTelepresence (6) -- Telepresence device which is sending single video stream. tripleTelepresence (7) -- Telepresence device which is sending three video streams. telepresenceMultipointSwitch (8) -- Telepresence Multipoint Switch. telepresenceRecordingServer (9) -- Telepresence Recording Server. telepresenceTranscodingDevice(10) -- Telepresence Transcoding Device."


class CtpcCodecType(TextualConvention, Integer32):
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
              8,
              9,
              10,
              11,
              12,
              13,
              14)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("aaclc", 3),
          ("aacld", 4),
          ("g711A", 5),
          ("g711U", 6),
          ("g722", 7),
          ("g7221", 8),
          ("g728", 9),
          ("g729", 10),
          ("h263", 11),
          ("h264", 12),
          ("aacldLatm", 13),
          ("h265", 14))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the codec type of a stream. unknown (1) -- Codec type is not known. other (2) -- Codec type is not listed. aaclc (3) -- Advanced Audio Coding, Low Complexity. aacld (4) -- MPEG-4 Low Delay Audio Codec. g711A (5) -- G.711 A-Law audio codec. g711U (6) -- G.711 U-Law audio codec. g722 (7) -- G.722 audio codec. g7221 (8) -- G.7221 audio codec. g728 (9) -- G.728 audio codec. g729 (10) -- G.729 audio codec. h263 (11) -- H.263 video codec. h264 (12) -- H.264 video codec. aacldLatm (13) -- Advanced Audio Coding, Low Delay, -- Low-overhead MPEG4 Audio Transport -- Multiplexing. h265 (14) -- H.265 video codec."


class CtpcMgmtSysConnStatusCode(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("other", 2),
          ("internalError", 3),
          ("notRegister", 4),
          ("registered", 5),
          ("registraionFailure", 6))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the management system connection status. unknown (1) -- Call management system connection status is unknown. other (2) -- Call management system connection status is not listed. internalError (3) -- Telepresence system has internal system error to return call management system connection status. notRegister (4) -- Telepresence system is not register to the call management system. registered (5) -- Telepresence registered to a call management system. registrationFailure (6) -- Call management system registration failed."


class CtpcCallTerminationCode(TextualConvention, Integer32):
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
              8,
              9,
              10,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("internalError", 3),
          ("localDisconnected", 4),
          ("remoteDisconnected", 5),
          ("networkCongestion", 6),
          ("mediaNegotiationFailure", 7),
          ("securityConfigMismatched", 8),
          ("incompatibleRemoteEndPt", 9),
          ("serviceUnavailable", 10),
          ("remoteTerminatedWithError", 11),
          ("incall", 12))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies a call termination reason. unknown (1) -- Call termination reason is unknown. other (2) -- Call termination reason is not listed. internalError (3) -- Telepresence system has internal system error to return call termination reason. localDisconnected (4) -- Call is terminated due to local user disconnected. remoteDisconnected (5) -- Call is terminated due to remote user disconnected. networkCongestion (6) -- Call is terminated due to network congestion. mediaNegotiationFailure (7) -- Call is terminated due to media negotiation failure. securityConfigMismatched (8) -- Call is terminated due to security configuration mismatched. incompatibleRemoteEndPt (9) -- Call is terminated due to incompatible remote end point. serviceUnavailable (10) -- Call cannot be routed due to service unavailable. remoteTerminatedWithError (11) -- Call is terminated due to remote end point termination with error. incall (12) -- Call is not terminated yet."


# MIB Managed Objects in the order of their OIDs

_CiscoTelepresenceCallMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTelepresenceCallMIBNotifs = _CiscoTelepresenceCallMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 0)
)
_CiscoTelepresenceCallMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTelepresenceCallMIBObjects = _CiscoTelepresenceCallMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1)
)
_CtpcObjects_ObjectIdentity = ObjectIdentity
ctpcObjects = _CtpcObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 1)
)


class _CtpcStatNotifyEnable_Type(TruthValue):
    """Custom type ctpcStatNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtpcStatNotifyEnable_Type.__name__ = "TruthValue"
_CtpcStatNotifyEnable_Object = MibScalar
ctpcStatNotifyEnable = _CtpcStatNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 1, 1),
    _CtpcStatNotifyEnable_Type()
)
ctpcStatNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcStatNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatNotifyEnable.setDescription("This object controls generation of notifications for the real-time call statistics data monitoring. Call statistics monitoring threshold can be set by creating a corresponding ctpcStatMonitoredEntry. Notification will be generated based on the value of the ctpcStatStartupAlarm and the thresholds. When the object is 'true', the agent will generate notification when the monitoring threshold is crossed. When the object is 'false', the agent will not generate notification when the monitoring threshold is crossed.")


class _CtpcMgmtSysConnNotifyEnable_Type(TruthValue):
    """Custom type ctpcMgmtSysConnNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtpcMgmtSysConnNotifyEnable_Type.__name__ = "TruthValue"
_CtpcMgmtSysConnNotifyEnable_Object = MibScalar
ctpcMgmtSysConnNotifyEnable = _CtpcMgmtSysConnNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 1, 2),
    _CtpcMgmtSysConnNotifyEnable_Type()
)
ctpcMgmtSysConnNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnNotifyEnable.setDescription("This object controls generation of notifications for call management system connection state changes. When the object is 'true', the agent will generate notification when call management system connection state changes. When the object is 'false', the agent will not generate notification when call management system connection state changes.")
_CtpcInfoObjects_ObjectIdentity = ObjectIdentity
ctpcInfoObjects = _CtpcInfoObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2)
)
_CtpcLocalAddrType_Type = InetAddressType
_CtpcLocalAddrType_Object = MibScalar
ctpcLocalAddrType = _CtpcLocalAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 1),
    _CtpcLocalAddrType_Type()
)
ctpcLocalAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcLocalAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalAddrType.setDescription("This object specifies the type of address contained in the corresponding instance of ctpcLocalAddr.")
_CtpcLocalAddr_Type = InetAddress
_CtpcLocalAddr_Object = MibScalar
ctpcLocalAddr = _CtpcLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 2),
    _CtpcLocalAddr_Type()
)
ctpcLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalAddr.setDescription("This object specifies the address of the system in the format given by the corresponding instance of ctpcLocalAddrType.")
_CtpcLocalDirNumTable_Object = MibTable
ctpcLocalDirNumTable = _CtpcLocalDirNumTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ctpcLocalDirNumTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalDirNumTable.setDescription("A table of information about E.164 numbers assigned to the Telepresence system. The directory numbers usually are specified by the call management system. Some Telepresence systems have only one E.164 number assigned.")
_CtpcLocalDirNumEntry_Object = MibTableRow
ctpcLocalDirNumEntry = _CtpcLocalDirNumEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 3, 1)
)
ctpcLocalDirNumEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcLocalDirNumIndex"),
)
if mibBuilder.loadTexts:
    ctpcLocalDirNumEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalDirNumEntry.setDescription("An entry containing information about one E.164 number.")
_CtpcLocalDirNumIndex_Type = Unsigned32
_CtpcLocalDirNumIndex_Object = MibTableColumn
ctpcLocalDirNumIndex = _CtpcLocalDirNumIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 3, 1, 1),
    _CtpcLocalDirNumIndex_Type()
)
ctpcLocalDirNumIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcLocalDirNumIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalDirNumIndex.setDescription("The object specifies a unique index for a local directory number entry associates to the system.")
_CtpcLocalDirNum_Type = CtpcE164Address
_CtpcLocalDirNum_Object = MibTableColumn
ctpcLocalDirNum = _CtpcLocalDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 3, 1, 2),
    _CtpcLocalDirNum_Type()
)
ctpcLocalDirNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcLocalDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalDirNum.setDescription("This object specifies the directory number of the Telepresence system.")
_CtpcExtNumberMask_Type = SnmpAdminString
_CtpcExtNumberMask_Object = MibTableColumn
ctpcExtNumberMask = _CtpcExtNumberMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 3, 1, 3),
    _CtpcExtNumberMask_Type()
)
ctpcExtNumberMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcExtNumberMask.setStatus("current")
if mibBuilder.loadTexts:
    ctpcExtNumberMask.setDescription("This object indicates the external number mask that configured in the management system. For example, if ctpcExtNumberMask is configured as 9728XXXXX, and ctpcLocalDirNum is configured as 12345, the external caller shall see the Directory Number (DN) as 972812345")


class _CtpcMode_Type(Integer32):
    """Custom type ctpcMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noMgmtSys", 1),
          ("mgmtSys", 2))
    )


_CtpcMode_Type.__name__ = "Integer32"
_CtpcMode_Object = MibScalar
ctpcMode = _CtpcMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 4),
    _CtpcMode_Type()
)
ctpcMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMode.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMode.setDescription("This object specifies the system configured call mode. It indicates if the call is processed by call management system or not. nonMgmtSys(1) -- Telepresence system that does not connect to any call management system such as Cisco Unified Communication Manager (CUCM). mgmtSys (2) -- Telepresence system that connects to a call management system. Note that some Telepresence systems support 'mgmtSys' only.")
_CtpcActiveMgmtSysIndex_Type = Unsigned32
_CtpcActiveMgmtSysIndex_Object = MibScalar
ctpcActiveMgmtSysIndex = _CtpcActiveMgmtSysIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 5),
    _CtpcActiveMgmtSysIndex_Type()
)
ctpcActiveMgmtSysIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcActiveMgmtSysIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcActiveMgmtSysIndex.setDescription("This object specifies the value of ctpcMgmtSysIndex which the Telepresence system currently connects. If the system is in 'nonMgmtSys' mode, this object will have value '0'")
_CtpcMgmtSysTable_Object = MibTable
ctpcMgmtSysTable = _CtpcMgmtSysTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6)
)
if mibBuilder.loadTexts:
    ctpcMgmtSysTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysTable.setDescription("A table of configured call management systems.")
_CtpcMgmtSysEntry_Object = MibTableRow
ctpcMgmtSysEntry = _CtpcMgmtSysEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1)
)
ctpcMgmtSysEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysIndex"),
)
if mibBuilder.loadTexts:
    ctpcMgmtSysEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysEntry.setDescription("An entry contains information about a call management system.")


class _CtpcMgmtSysIndex_Type(Unsigned32):
    """Custom type ctpcMgmtSysIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpcMgmtSysIndex_Type.__name__ = "Unsigned32"
_CtpcMgmtSysIndex_Object = MibTableColumn
ctpcMgmtSysIndex = _CtpcMgmtSysIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1, 1),
    _CtpcMgmtSysIndex_Type()
)
ctpcMgmtSysIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcMgmtSysIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysIndex.setDescription("This object specifies a unique index for a call management system entry.")
_CtpcMgmtSysAddrType_Type = InetAddressType
_CtpcMgmtSysAddrType_Object = MibTableColumn
ctpcMgmtSysAddrType = _CtpcMgmtSysAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1, 2),
    _CtpcMgmtSysAddrType_Type()
)
ctpcMgmtSysAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysAddrType.setDescription("This object specifies the type of address contained in the corresponding instance of ctpcMgmtSysAddr.")
_CtpcMgmtSysAddr_Type = InetAddress
_CtpcMgmtSysAddr_Object = MibTableColumn
ctpcMgmtSysAddr = _CtpcMgmtSysAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1, 3),
    _CtpcMgmtSysAddr_Type()
)
ctpcMgmtSysAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysAddr.setDescription("This object specifies a call management system address which a Telepresence system can connect to if it is in 'mgmtSys' mode. It is in the format given by the corresponding instance of ctpcMgmtSysAddrType.")
_CtpcMgmtSysConnStatus_Type = CtpcMgmtSysConnStatusCode
_CtpcMgmtSysConnStatus_Object = MibTableColumn
ctpcMgmtSysConnStatus = _CtpcMgmtSysConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1, 4),
    _CtpcMgmtSysConnStatus_Type()
)
ctpcMgmtSysConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnStatus.setDescription("This object specifies the last connection state between the Telepresence and a call management system.")
_CtpcMgmtSysSIPRespCode_Type = Unsigned32
_CtpcMgmtSysSIPRespCode_Object = MibTableColumn
ctpcMgmtSysSIPRespCode = _CtpcMgmtSysSIPRespCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 6, 1, 5),
    _CtpcMgmtSysSIPRespCode_Type()
)
ctpcMgmtSysSIPRespCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysSIPRespCode.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysSIPRespCode.setReference("RFC 3261, section 21")
if mibBuilder.loadTexts:
    ctpcMgmtSysSIPRespCode.setDescription("This object specifies the last SIP response code from call management system.")
_CtpcTxDscpTelepresenceConfigured_Type = Dscp
_CtpcTxDscpTelepresenceConfigured_Object = MibScalar
ctpcTxDscpTelepresenceConfigured = _CtpcTxDscpTelepresenceConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 7),
    _CtpcTxDscpTelepresenceConfigured_Type()
)
ctpcTxDscpTelepresenceConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxDscpTelepresenceConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxDscpTelepresenceConfigured.setDescription("This object specifies the configured DSCP for all outgoing streams for a Telepresence call.")
_CtpcTxDscpAudioConfigured_Type = Dscp
_CtpcTxDscpAudioConfigured_Object = MibScalar
ctpcTxDscpAudioConfigured = _CtpcTxDscpAudioConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 2, 8),
    _CtpcTxDscpAudioConfigured_Type()
)
ctpcTxDscpAudioConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxDscpAudioConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxDscpAudioConfigured.setDescription("This object specifies the configured DSCP for outgoing streams for audio-only call.")
_CtpcStatMonitorObjects_ObjectIdentity = ObjectIdentity
ctpcStatMonitorObjects = _CtpcStatMonitorObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3)
)
_CtpcStatMonitoredTable_Object = MibTable
ctpcStatMonitoredTable = _CtpcStatMonitoredTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ctpcStatMonitoredTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredTable.setDescription("A table of configuration information for the monitoring of statistics of active Telepresence calls. The monitoring feature has a hysteresis mechanism to limit the generation of events. This mechanism generates one event as a threshold is crossed in the appropriate direction. No more events are generated for that threshold until the opposite threshold is crossed.")
_CtpcStatMonitoredEntry_Object = MibTableRow
ctpcStatMonitoredEntry = _CtpcStatMonitoredEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1)
)
ctpcStatMonitoredEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatMonitoredType"),
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatMonitoredStreamType"),
)
if mibBuilder.loadTexts:
    ctpcStatMonitoredEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredEntry.setDescription("An entry contains a particular threshold configuration on an attribute for a stream type. For example, if latency of video stream is configured; average period latency of active Telepresence calls will be monitored. A management station wishing to monitor a call statistical attribute should create the associated instance of the row status. Once the appropriate instance of all the configuration objects have been created, either by an explicit SNMP set request or by default, the row status should be set to 'active' to initiate the monitoring request. Note that only active call streams are monitored.")
_CtpcStatMonitoredType_Type = CtpcStatMonitoredAttribute
_CtpcStatMonitoredType_Object = MibTableColumn
ctpcStatMonitoredType = _CtpcStatMonitoredType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 1),
    _CtpcStatMonitoredType_Type()
)
ctpcStatMonitoredType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcStatMonitoredType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredType.setDescription("This object specifies a statistical attribute which to be monitored.")


class _CtpcStatMonitoredStreamType_Type(Integer32):
    """Custom type ctpcStatMonitoredStreamType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("all", 0),
          ("video", 1),
          ("audio", 2))
    )


_CtpcStatMonitoredStreamType_Type.__name__ = "Integer32"
_CtpcStatMonitoredStreamType_Object = MibTableColumn
ctpcStatMonitoredStreamType = _CtpcStatMonitoredStreamType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 2),
    _CtpcStatMonitoredStreamType_Type()
)
ctpcStatMonitoredStreamType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcStatMonitoredStreamType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredStreamType.setDescription("This object specifies a active Telepresence stream type which to be monitored. If the value of this object is 'all', all stream types are monitored with the corresponding ctpcStatRisingThreshold and/or ctpcStatFallingThreshold for ctpcStatMonitoredType. Moreover, if this value is 'all', there cannot be another row for the same value of ctpcStatMonitoredType which is either 'video' or 'audio'. If ctpcStatMonitoredType has value latency(1) or authFailurePacket(4), this object will have value '0'. Note that some Telepresence systems may not support different thresholds for different stream type.")
_CtpcStatMonitoredUnit_Type = CtpcStatMonitoredAttributeUnit
_CtpcStatMonitoredUnit_Object = MibTableColumn
ctpcStatMonitoredUnit = _CtpcStatMonitoredUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 3),
    _CtpcStatMonitoredUnit_Type()
)
ctpcStatMonitoredUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatMonitoredUnit.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredUnit.setDescription("This object specifies the corresponding unit of a monitoring attribute. The following table lists the possible values of this object, given the value of the corresponding instance of ctpcStatMonitoredType. ctpcStatMonitoredType ctpcStatMonitoredUnit ---------------------------------------------------- latency(1) milliseconds(1) jitter(2) milliseconds(1) packetLoss(3) micropercent(2) authFailurePacket(4) packets(3)")
_CtpcStatRisingThreshold_Type = Unsigned32
_CtpcStatRisingThreshold_Object = MibTableColumn
ctpcStatRisingThreshold = _CtpcStatRisingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 4),
    _CtpcStatRisingThreshold_Type()
)
ctpcStatRisingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcStatRisingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatRisingThreshold.setDescription("This object specifies the rising threshold of a monitoring attribute. When the call period value of the corresponding attribute is greater than or equal to this threshold, a single event will be generated. A single event will also be generated if the first call period value of the corresponding attribute after this entry becomes 'active' is greater than or equal to this threshold and the associated ctpcStatStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3). After a rising event is generated, another such event will not be generated until the call period value of the corresponding attribute falls below this threshold and reaches the corresponding ctpcStatFallingThreshold. If this object is not specified when the row is created, default value based on the value of the corresponding instance of ctpcStatMonitoredType may be set by the agent. This object may not be modified if the associated ctpcStatMonitoredStatus object is equal to active(1).")
_CtpcStatFallingThreshold_Type = Unsigned32
_CtpcStatFallingThreshold_Object = MibTableColumn
ctpcStatFallingThreshold = _CtpcStatFallingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 5),
    _CtpcStatFallingThreshold_Type()
)
ctpcStatFallingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcStatFallingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatFallingThreshold.setDescription("This object specifies the falling threshold of a monitoring attribute. When the call period value of the corresponding attribute is less than or equal to this threshold, [ and the value at the last sampling interval was greater than this threshold, ] a single event will be generated. A single event will also be generated if the first call period value of the corresponding attribute after this entry becomes 'active' is less than or equal to this threshold and the associated ctpcStatStartupAlarm is equal to fallingAlarm(1) or risingOrFallingAlarm(3). After a falling event is generated, another such event will not be generated until the call period value of the corresponding attribute rises above this threshold and reaches the corresponding ctpcStatRisingThreshold. If this object is not specified when the row is created, default value based on the value of the corresponding instance of ctpcStatMonitoredType may be set by the agent. This object may not be modified if the associated ctpcStatMonitoredStatus object is equal to active(1).")


class _CtpcStatStartupAlarm_Type(CtpcStatAlarmMode):
    """Custom type ctpcStatStartupAlarm based on CtpcStatAlarmMode"""
    defaultValue = 3


_CtpcStatStartupAlarm_Type.__name__ = "CtpcStatAlarmMode"
_CtpcStatStartupAlarm_Object = MibTableColumn
ctpcStatStartupAlarm = _CtpcStatStartupAlarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 6),
    _CtpcStatStartupAlarm_Type()
)
ctpcStatStartupAlarm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcStatStartupAlarm.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatStartupAlarm.setDescription("This object specifies the alarm that may be sent after the entry is first set to valid. If the first sample after this entry becomes valid is greater than or equal to the ctpcStatRisingThreshold and ctpcStatStartupAlarm is equal to risingAlarm(1) or risingOrFallingAlarm(3), then a single rising alarm will be generated. If the first sample after this entry becomes valid is less than or equal to the ctpcStatFallingThreshold and ctpcStatStartupAlarm is equal to fallingAlarm(2) or risingOrFallingAlarm(3), then a single falling alarm will be generated. This object may not be modified if the associated ctpcStatMonitoredStatus object is equal to active(1).")
_CtpcStatMonitoredStatus_Type = RowStatus
_CtpcStatMonitoredStatus_Object = MibTableColumn
ctpcStatMonitoredStatus = _CtpcStatMonitoredStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 3, 1, 1, 7),
    _CtpcStatMonitoredStatus_Type()
)
ctpcStatMonitoredStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcStatMonitoredStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatMonitoredStatus.setDescription("This object specifies the status of ctpcStatMonitoredEntry. Once the entry status is set to 'active', the call statistics monitoring will be started. If this object is set to 'notInService' or 'destroy', the monitoring will be disabled to the corresponding stream type on the corresponding monitoring attribute.")
_CtpcStatObjects_ObjectIdentity = ObjectIdentity
ctpcStatObjects = _CtpcStatObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4)
)
_CtpcStatOverallCalls_Type = Unsigned32
_CtpcStatOverallCalls_Object = MibScalar
ctpcStatOverallCalls = _CtpcStatOverallCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 1),
    _CtpcStatOverallCalls_Type()
)
ctpcStatOverallCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatOverallCalls.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatOverallCalls.setDescription("This object specifies total number of calls since Telepresence system was first in service. When it reaches a maximum value of 2^32-1 (4294967295 decimal), it wraps around and starts increasing again from '1'.")
_CtpcStatOverallCallTime_Type = Unsigned32
_CtpcStatOverallCallTime_Object = MibScalar
ctpcStatOverallCallTime = _CtpcStatOverallCallTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 2),
    _CtpcStatOverallCallTime_Type()
)
ctpcStatOverallCallTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatOverallCallTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatOverallCallTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcStatOverallCallTime.setDescription("This object specifies elapsed time of calls since Telepresence system was first in service. When it reaches a maximum value of 2^32-1 (4294967295 decimal), it wraps around and starts increasing again from '1'.")
_CtpcStatTotalCalls_Type = Unsigned32
_CtpcStatTotalCalls_Object = MibScalar
ctpcStatTotalCalls = _CtpcStatTotalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 3),
    _CtpcStatTotalCalls_Type()
)
ctpcStatTotalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatTotalCalls.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatTotalCalls.setDescription("This object specifies total number of calls since Telepresence system was last rebooted. When it reaches a maximum value of 2^32-1 (4294967295 decimal), it wraps around and starts increasing again from '1'.")
_CtpcStatTotalCallTime_Type = Unsigned32
_CtpcStatTotalCallTime_Object = MibScalar
ctpcStatTotalCallTime = _CtpcStatTotalCallTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 4),
    _CtpcStatTotalCallTime_Type()
)
ctpcStatTotalCallTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatTotalCallTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatTotalCallTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcStatTotalCallTime.setDescription("This object specifies elapsed time of calls since Telepresence system was last rebooted. When it reaches a maximum value of 2^32-1 (4294967295 decimal), it wraps around and starts increasing again from '1'.")


class _CtpcSamplePeriod_Type(Unsigned32):
    """Custom type ctpcSamplePeriod based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 300),
    )


_CtpcSamplePeriod_Type.__name__ = "Unsigned32"
_CtpcSamplePeriod_Object = MibScalar
ctpcSamplePeriod = _CtpcSamplePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 5),
    _CtpcSamplePeriod_Type()
)
ctpcSamplePeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcSamplePeriod.setStatus("current")
if mibBuilder.loadTexts:
    ctpcSamplePeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcSamplePeriod.setDescription("This object specifies a sample period by which the following objects are based on: ctpcAvgPeriodLatency, ctpcMaxPeriodLatency, ctpcTxPeriodLostPackets, ctpcRxPeriodLostPackets, ctpcAvgPeriodJitter, ctpcMaxPeriodJitter")


class _CtpcTableSize_Type(Integer32):
    """Custom type ctpcTableSize based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 500),
    )


_CtpcTableSize_Type.__name__ = "Integer32"
_CtpcTableSize_Object = MibScalar
ctpcTableSize = _CtpcTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 6),
    _CtpcTableSize_Type()
)
ctpcTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTableSize.setDescription("This object specifies the maximum number of entries of the ctpcTable. Some agents restrict the maximum value of this object to be less than 500. When the capacity of the ctpcTable has reached the value specified by this object, then the agent deletes the oldest entry in order to accommodate the new entry. When this object is set to '-1', ctpcTableSize will not set maximum entries that ctpcTable is contained. The table size in turns may be limited by the associated MIB such as CISCO-TELEPRESENCE-MEETING-MIB.")


class _CtpcTableLastIndex_Type(Unsigned32):
    """Custom type ctpcTableLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CtpcTableLastIndex_Type.__name__ = "Unsigned32"
_CtpcTableLastIndex_Object = MibScalar
ctpcTableLastIndex = _CtpcTableLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 7),
    _CtpcTableLastIndex_Type()
)
ctpcTableLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTableLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTableLastIndex.setDescription("This object specifies the value of the ctpcIndex object corresponding to the last entry added to the table. When it reaches a maximum value of 2^32-1 (4294967295 decimal), it wraps around and starts increasing again from '1'.")
_CtpcTable_Object = MibTable
ctpcTable = _CtpcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8)
)
if mibBuilder.loadTexts:
    ctpcTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTable.setDescription("A table for Telepresence call information. After management system initialization (i.e. when sysUpTime is reset to zero), this table records all calls until it reaches its capacity specifed in ctpcTableSize. Thereafter, it remains full by retaining the most recent calls information.")
_CtpcEntry_Object = MibTableRow
ctpcEntry = _CtpcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1)
)
ctpcEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcIndex"),
)
if mibBuilder.loadTexts:
    ctpcEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcEntry.setDescription("An entry contains information of a Telepresence supported call. Some Telepresence systems support both audio-video call and audio-addin call. A management station wishing to create a call should create the associated instance of the row status and the remote directory number objects. ctpcIndex should be set to the next-to-be-assigned number of ctpcTableLastIndex. An instance of ctpcRemoteDirNum is required to create a call. Once the appropriate instance of all the configuration objects have been created, the row status should be set to active to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo. Once a call entry has been activated, it cannot be stopped. Instance of ctpcState on the created row reports the latest status of the newly created call. If a Telepresence system receives a call, a unique index will be chosen and an entry will be created by the agent, ctpcRowStatus will be set to active, and ctpcRemoteDirNum will be filled by agent if it is known.")


class _CtpcIndex_Type(Unsigned32):
    """Custom type ctpcIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpcIndex_Type.__name__ = "Unsigned32"
_CtpcIndex_Object = MibTableColumn
ctpcIndex = _CtpcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 1),
    _CtpcIndex_Type()
)
ctpcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcIndex.setDescription("This object specifies a unique identification of a call entry. If the chosen ctpcIndex value for the row creation is already in use by an existing entry, SNMP SetRequest to the ctpcIndex value will fail.")
_CtpcRemoteDirNum_Type = CtpcE164Address
_CtpcRemoteDirNum_Object = MibTableColumn
ctpcRemoteDirNum = _CtpcRemoteDirNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 2),
    _CtpcRemoteDirNum_Type()
)
ctpcRemoteDirNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcRemoteDirNum.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRemoteDirNum.setDescription("This object specifies the remote directory number of a call. Once the ctpcRowStatus is set to 'active', the ctpcRemoteDirNum cannot be changed.")


class _CtpcLocalSIPCallId_Type(SnmpAdminString):
    """Custom type ctpcLocalSIPCallId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtpcLocalSIPCallId_Type.__name__ = "SnmpAdminString"
_CtpcLocalSIPCallId_Object = MibTableColumn
ctpcLocalSIPCallId = _CtpcLocalSIPCallId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 3),
    _CtpcLocalSIPCallId_Type()
)
ctpcLocalSIPCallId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcLocalSIPCallId.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLocalSIPCallId.setReference("RFC 3261 SIP: Session Initiation Protocol Section 8.1.1.4")
if mibBuilder.loadTexts:
    ctpcLocalSIPCallId.setDescription("This object specifies the local SIP call ID.")
_CtpcTxDestAddrType_Type = InetAddressType
_CtpcTxDestAddrType_Object = MibTableColumn
ctpcTxDestAddrType = _CtpcTxDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 4),
    _CtpcTxDestAddrType_Type()
)
ctpcTxDestAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxDestAddrType.setDescription("This object specifies the address type of the corresponding instance of ctpcTxDestAddr.")
_CtpcTxDestAddr_Type = InetAddress
_CtpcTxDestAddr_Object = MibTableColumn
ctpcTxDestAddr = _CtpcTxDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 5),
    _CtpcTxDestAddr_Type()
)
ctpcTxDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxDestAddr.setDescription("This object specifies the address of the media packets forwarded to in the format given by the corresponding instance of ctpcTxDestAddrType.")
_CtpcStartDateAndTime_Type = DateAndTime
_CtpcStartDateAndTime_Object = MibTableColumn
ctpcStartDateAndTime = _CtpcStartDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 6),
    _CtpcStartDateAndTime_Type()
)
ctpcStartDateAndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStartDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStartDateAndTime.setDescription("This object specifies the value of local date and time when a call is started.")
_CtpcDuration_Type = Unsigned32
_CtpcDuration_Object = MibTableColumn
ctpcDuration = _CtpcDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 7),
    _CtpcDuration_Type()
)
ctpcDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcDuration.setStatus("current")
if mibBuilder.loadTexts:
    ctpcDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcDuration.setDescription("This object specifies the elapsed time since the call established.")


class _CtpcType_Type(Integer32):
    """Custom type ctpcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("audioVideo", 1),
          ("audioOnly", 2),
          ("unknown", 3))
    )


_CtpcType_Type.__name__ = "Integer32"
_CtpcType_Object = MibTableColumn
ctpcType = _CtpcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 8),
    _CtpcType_Type()
)
ctpcType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcType.setDescription("This object specifies the call type. audioVideo (1) -- Telepresence call. audioOnly (2) -- Audio call. unknown (3) -- The system cannot detect the type of a call. Some Telepresence systems only support audio-video call.")


class _CtpcSecurity_Type(Integer32):
    """Custom type ctpcSecurity based on Integer32"""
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
        *(("nonSecured", 1),
          ("authenticated", 2),
          ("secured", 3),
          ("unknown", 4))
    )


_CtpcSecurity_Type.__name__ = "Integer32"
_CtpcSecurity_Object = MibTableColumn
ctpcSecurity = _CtpcSecurity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 9),
    _CtpcSecurity_Type()
)
ctpcSecurity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcSecurity.setStatus("current")
if mibBuilder.loadTexts:
    ctpcSecurity.setDescription("This object specifies the call security level. nonSecured (1) -- Neither media packets nor signaling packets are encrypted. authenticated (2) -- Signaling packets are authenticated and/or encrypted but not the media packets. secured (3) -- Both media packets and signaling packets are encrypted. unknown (4) -- Cannot detect the security state of a call.")


class _CtpcDirection_Type(Integer32):
    """Custom type ctpcDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("incoming", 1),
          ("outgoing", 2),
          ("unknown", 3))
    )


_CtpcDirection_Type.__name__ = "Integer32"
_CtpcDirection_Object = MibTableColumn
ctpcDirection = _CtpcDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 10),
    _CtpcDirection_Type()
)
ctpcDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcDirection.setStatus("current")
if mibBuilder.loadTexts:
    ctpcDirection.setDescription("This object specifies the call direction. incoming (1) -- The system received a call. outgoing (2) -- The system initiated a call. unknown (3) -- The system cannot detect the direction -- of a call.")
_CtpcState_Type = CtpcStateCode
_CtpcState_Object = MibTableColumn
ctpcState = _CtpcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 11),
    _CtpcState_Type()
)
ctpcState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcState.setStatus("current")
if mibBuilder.loadTexts:
    ctpcState.setDescription("This object specifies the call state.")
_CtpcInitialBitRate_Type = Unsigned32
_CtpcInitialBitRate_Object = MibTableColumn
ctpcInitialBitRate = _CtpcInitialBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 12),
    _CtpcInitialBitRate_Type()
)
ctpcInitialBitRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcInitialBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcInitialBitRate.setUnits("kbps")
if mibBuilder.loadTexts:
    ctpcInitialBitRate.setDescription("This object specifies the initial bit rate of a Telepresence call.")
_CtpcLatestBitRate_Type = Unsigned32
_CtpcLatestBitRate_Object = MibTableColumn
ctpcLatestBitRate = _CtpcLatestBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 13),
    _CtpcLatestBitRate_Type()
)
ctpcLatestBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcLatestBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcLatestBitRate.setUnits("kbps")
if mibBuilder.loadTexts:
    ctpcLatestBitRate.setDescription("This object specifies the current bit rate of a call. Telepresence call's bit rate may be lowered automatically due to network congestion.")
_CtpcRowStatus_Type = RowStatus
_CtpcRowStatus_Object = MibTableColumn
ctpcRowStatus = _CtpcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 14),
    _CtpcRowStatus_Type()
)
ctpcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctpcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRowStatus.setDescription("This object specifies the entry status of ctpcEntry. Once ctpcRowStatus is set to 'active', the call creation cannot be stopped. Changing the value of this object from 'active' to 'notInService' or 'destroy' will likely have consequences of call termination and/or losing the call statistics information. Thus, write access to this object is inappropriate for most of the Telepresence systems, and many implementations will choose not to support write-access for this object.")
_CtpcAttributes_Type = CtpcAttributes
_CtpcAttributes_Object = MibTableColumn
ctpcAttributes = _CtpcAttributes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 15),
    _CtpcAttributes_Type()
)
ctpcAttributes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcAttributes.setStatus("current")
if mibBuilder.loadTexts:
    ctpcAttributes.setDescription("This object specifies the connection mode of a call.")
_CtpcRemoteDevice_Type = CtpcRemoteDeviceType
_CtpcRemoteDevice_Object = MibTableColumn
ctpcRemoteDevice = _CtpcRemoteDevice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 16),
    _CtpcRemoteDevice_Type()
)
ctpcRemoteDevice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRemoteDevice.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRemoteDevice.setDescription("This object specifies the remote device type.")
_CtpcCallTermReason_Type = CtpcCallTerminationCode
_CtpcCallTermReason_Object = MibTableColumn
ctpcCallTermReason = _CtpcCallTermReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 8, 1, 17),
    _CtpcCallTermReason_Type()
)
ctpcCallTermReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcCallTermReason.setStatus("current")
if mibBuilder.loadTexts:
    ctpcCallTermReason.setDescription("This object specifies the call termination reason.")
_CtpcStatStreamTypeTable_Object = MibTable
ctpcStatStreamTypeTable = _CtpcStatStreamTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9)
)
if mibBuilder.loadTexts:
    ctpcStatStreamTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatStreamTypeTable.setDescription("A table of stream type information of a call.")
_CtpcStatStreamTypeEntry_Object = MibTableRow
ctpcStatStreamTypeEntry = _CtpcStatStreamTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1)
)
ctpcStatStreamTypeEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcIndex"),
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStreamType"),
)
if mibBuilder.loadTexts:
    ctpcStatStreamTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatStreamTypeEntry.setDescription("An entry contains information on a particular stream type of a call. The entry will be deleted when the corresponding ctpcEntry specified by ctpcIndex is removed.")
_CtpcStreamType_Type = CtpcStreamMediaType
_CtpcStreamType_Object = MibTableColumn
ctpcStreamType = _CtpcStreamType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 1),
    _CtpcStreamType_Type()
)
ctpcStreamType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcStreamType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStreamType.setDescription("This object specifies the call stream type.")
_CtpcAvgPeriodLatency_Type = Gauge32
_CtpcAvgPeriodLatency_Object = MibTableColumn
ctpcAvgPeriodLatency = _CtpcAvgPeriodLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 2),
    _CtpcAvgPeriodLatency_Type()
)
ctpcAvgPeriodLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcAvgPeriodLatency.setStatus("current")
if mibBuilder.loadTexts:
    ctpcAvgPeriodLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcAvgPeriodLatency.setDescription("This object specifies the average latency for the last sample period specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")
_CtpcAvgCallLatency_Type = Gauge32
_CtpcAvgCallLatency_Object = MibTableColumn
ctpcAvgCallLatency = _CtpcAvgCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 3),
    _CtpcAvgCallLatency_Type()
)
ctpcAvgCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcAvgCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ctpcAvgCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcAvgCallLatency.setDescription("This object specifies the average latency for the duration of a call.")
_CtpcMaxPeriodLatency_Type = Gauge32
_CtpcMaxPeriodLatency_Object = MibTableColumn
ctpcMaxPeriodLatency = _CtpcMaxPeriodLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 4),
    _CtpcMaxPeriodLatency_Type()
)
ctpcMaxPeriodLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxPeriodLatency.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxPeriodLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcMaxPeriodLatency.setDescription("This object specifies the maximum latency among all the sample periods.")
_CtpcMaxCallLatency_Type = Gauge32
_CtpcMaxCallLatency_Object = MibTableColumn
ctpcMaxCallLatency = _CtpcMaxCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 5),
    _CtpcMaxCallLatency_Type()
)
ctpcMaxCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcMaxCallLatency.setDescription("This object specifies the maximum latency for the duration of a call.")
_CtpcMaxCallLatencyRecTime_Type = Unsigned32
_CtpcMaxCallLatencyRecTime_Object = MibTableColumn
ctpcMaxCallLatencyRecTime = _CtpcMaxCallLatencyRecTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 6),
    _CtpcMaxCallLatencyRecTime_Type()
)
ctpcMaxCallLatencyRecTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxCallLatencyRecTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxCallLatencyRecTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcMaxCallLatencyRecTime.setDescription("This object specifies the elapsed time since the call is established when the maximum latency of a call is recorded.")
_CtpcMediaSrcPort_Type = Unsigned32
_CtpcMediaSrcPort_Object = MibTableColumn
ctpcMediaSrcPort = _CtpcMediaSrcPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 7),
    _CtpcMediaSrcPort_Type()
)
ctpcMediaSrcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMediaSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMediaSrcPort.setDescription("This object specifies the source port to transmit and receive the media.")
_CtpcMediaDestPort_Type = Unsigned32
_CtpcMediaDestPort_Object = MibTableColumn
ctpcMediaDestPort = _CtpcMediaDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 8),
    _CtpcMediaDestPort_Type()
)
ctpcMediaDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMediaDestPort.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMediaDestPort.setDescription("This object specifies the dest port to transmit and receive the media.")
_CtpcRxDscpCurrent_Type = Dscp
_CtpcRxDscpCurrent_Object = MibTableColumn
ctpcRxDscpCurrent = _CtpcRxDscpCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 9),
    _CtpcRxDscpCurrent_Type()
)
ctpcRxDscpCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxDscpCurrent.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxDscpCurrent.setDescription("This object specifies the DSCP marking for the current call's incoming stream.")
_CtpcRxDscpPrevious_Type = Dscp
_CtpcRxDscpPrevious_Object = MibTableColumn
ctpcRxDscpPrevious = _CtpcRxDscpPrevious_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 10),
    _CtpcRxDscpPrevious_Type()
)
ctpcRxDscpPrevious.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxDscpPrevious.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxDscpPrevious.setDescription("This object specifies the previous DSCP marking for the current call's incoming stream.")
_CtpcRxCoSCurrent_Type = QosLayer2Cos
_CtpcRxCoSCurrent_Object = MibTableColumn
ctpcRxCoSCurrent = _CtpcRxCoSCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 11),
    _CtpcRxCoSCurrent_Type()
)
ctpcRxCoSCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCoSCurrent.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCoSCurrent.setDescription("This object specifies the COS marking for the current call's incoming stream.")
_CtpcRxCoSPrevious_Type = QosLayer2Cos
_CtpcRxCoSPrevious_Object = MibTableColumn
ctpcRxCoSPrevious = _CtpcRxCoSPrevious_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 9, 1, 12),
    _CtpcRxCoSPrevious_Type()
)
ctpcRxCoSPrevious.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCoSPrevious.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCoSPrevious.setDescription("This object specifies the previous COS marking for the current call's incoming stream.")
_CtpcStatStreamSourceTable_Object = MibTable
ctpcStatStreamSourceTable = _CtpcStatStreamSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10)
)
if mibBuilder.loadTexts:
    ctpcStatStreamSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatStreamSourceTable.setDescription("A table for call stream source information.")
_CtpcStatStreamSourceEntry_Object = MibTableRow
ctpcStatStreamSourceEntry = _CtpcStatStreamSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1)
)
ctpcStatStreamSourceEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcIndex"),
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStreamType"),
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStreamSource"),
)
if mibBuilder.loadTexts:
    ctpcStatStreamSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatStreamSourceEntry.setDescription("An entry contains a stream source information of a call. The entry will be deleted when the corresponding ctpcEntry specified by ctpcIndex is removed.")
_CtpcStreamSource_Type = CtpcStreamSourceType
_CtpcStreamSource_Object = MibTableColumn
ctpcStreamSource = _CtpcStreamSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 1),
    _CtpcStreamSource_Type()
)
ctpcStreamSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcStreamSource.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStreamSource.setDescription("This object specifies the call stream source.")
_CtpcTxActive_Type = TruthValue
_CtpcTxActive_Object = MibTableColumn
ctpcTxActive = _CtpcTxActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 2),
    _CtpcTxActive_Type()
)
ctpcTxActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxActive.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxActive.setDescription("This object is set to 'true' if data transmit from a stream source is 'active'.")
_CtpcTxTotalBytes_Type = Counter64
_CtpcTxTotalBytes_Object = MibTableColumn
ctpcTxTotalBytes = _CtpcTxTotalBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 3),
    _CtpcTxTotalBytes_Type()
)
ctpcTxTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxTotalBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ctpcTxTotalBytes.setDescription("This object specifies the total number of bytes transmitted from a stream source.")
_CtpcTxTotalPackets_Type = Counter64
_CtpcTxTotalPackets_Object = MibTableColumn
ctpcTxTotalPackets = _CtpcTxTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 4),
    _CtpcTxTotalPackets_Type()
)
ctpcTxTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxTotalPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcTxTotalPackets.setDescription("This object specifies the total number of packets transmitted from a stream source.")
_CtpcTxLostPackets_Type = Counter64
_CtpcTxLostPackets_Object = MibTableColumn
ctpcTxLostPackets = _CtpcTxLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 5),
    _CtpcTxLostPackets_Type()
)
ctpcTxLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxLostPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcTxLostPackets.setDescription("This object specifies the number packets failed to deliver from a stream source.")


class _CtpcTxPeriodLostPackets_Type(Gauge32):
    """Custom type ctpcTxPeriodLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcTxPeriodLostPackets_Type.__name__ = "Gauge32"
_CtpcTxPeriodLostPackets_Object = MibTableColumn
ctpcTxPeriodLostPackets = _CtpcTxPeriodLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 6),
    _CtpcTxPeriodLostPackets_Type()
)
ctpcTxPeriodLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxPeriodLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxPeriodLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcTxPeriodLostPackets.setDescription("This object specifies the micropercent of packets failed to deliver from a stream source within the last sample period specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")


class _CtpcTxCallLostPackets_Type(Gauge32):
    """Custom type ctpcTxCallLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcTxCallLostPackets_Type.__name__ = "Gauge32"
_CtpcTxCallLostPackets_Object = MibTableColumn
ctpcTxCallLostPackets = _CtpcTxCallLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 7),
    _CtpcTxCallLostPackets_Type()
)
ctpcTxCallLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxCallLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxCallLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcTxCallLostPackets.setDescription("This object specifies the micropercent of packets failed to deliver from a stream source for the duration of a call.")
_CtpcTxIDRPackets_Type = Counter64
_CtpcTxIDRPackets_Object = MibTableColumn
ctpcTxIDRPackets = _CtpcTxIDRPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 8),
    _CtpcTxIDRPackets_Type()
)
ctpcTxIDRPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxIDRPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxIDRPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcTxIDRPackets.setDescription("This object specifies the number of IDR packets transmitted from a stream source.")
_CtpcTxShapingWindow_Type = Gauge32
_CtpcTxShapingWindow_Object = MibTableColumn
ctpcTxShapingWindow = _CtpcTxShapingWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 9),
    _CtpcTxShapingWindow_Type()
)
ctpcTxShapingWindow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxShapingWindow.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxShapingWindow.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcTxShapingWindow.setDescription("This object specifies the time span between the last video packet and first video packet of a transmitted video frame. This object is only applicable for video stream type.")
_CtpcRxActive_Type = TruthValue
_CtpcRxActive_Object = MibTableColumn
ctpcRxActive = _CtpcRxActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 10),
    _CtpcRxActive_Type()
)
ctpcRxActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxActive.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxActive.setDescription("This object is set to 'true' if data received by a stream source is 'active'.")
_CtpcRxTotalBytes_Type = Counter64
_CtpcRxTotalBytes_Object = MibTableColumn
ctpcRxTotalBytes = _CtpcRxTotalBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 11),
    _CtpcRxTotalBytes_Type()
)
ctpcRxTotalBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxTotalBytes.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxTotalBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    ctpcRxTotalBytes.setDescription("This object specifies the total number of bytes received by a stream source.")
_CtpcRxTotalPackets_Type = Counter64
_CtpcRxTotalPackets_Object = MibTableColumn
ctpcRxTotalPackets = _CtpcRxTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 12),
    _CtpcRxTotalPackets_Type()
)
ctpcRxTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxTotalPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxTotalPackets.setDescription("This object specifies the total number of packets received by a stream source.")
_CtpcRxLostPackets_Type = Counter64
_CtpcRxLostPackets_Object = MibTableColumn
ctpcRxLostPackets = _CtpcRxLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 13),
    _CtpcRxLostPackets_Type()
)
ctpcRxLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxLostPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxLostPackets.setDescription("This object specifies the number packets failed to reach a stream source.")


class _CtpcRxPeriodLostPackets_Type(Gauge32):
    """Custom type ctpcRxPeriodLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcRxPeriodLostPackets_Type.__name__ = "Gauge32"
_CtpcRxPeriodLostPackets_Object = MibTableColumn
ctpcRxPeriodLostPackets = _CtpcRxPeriodLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 14),
    _CtpcRxPeriodLostPackets_Type()
)
ctpcRxPeriodLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxPeriodLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxPeriodLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcRxPeriodLostPackets.setDescription("This object specifies the micropercent of packets failed to reach a stream source within the last sample period specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")


class _CtpcRxCallLostPackets_Type(Gauge32):
    """Custom type ctpcRxCallLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcRxCallLostPackets_Type.__name__ = "Gauge32"
_CtpcRxCallLostPackets_Object = MibTableColumn
ctpcRxCallLostPackets = _CtpcRxCallLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 15),
    _CtpcRxCallLostPackets_Type()
)
ctpcRxCallLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCallLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCallLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcRxCallLostPackets.setDescription("This object specifies the micropercent of packets failed to reach a stream source.")
_CtpcRxOutOfOrderPackets_Type = Counter64
_CtpcRxOutOfOrderPackets_Object = MibTableColumn
ctpcRxOutOfOrderPackets = _CtpcRxOutOfOrderPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 16),
    _CtpcRxOutOfOrderPackets_Type()
)
ctpcRxOutOfOrderPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxOutOfOrderPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxOutOfOrderPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxOutOfOrderPackets.setDescription("This object specifies the number packets received out of order by a stream source.")
_CtpcRxDuplicatePackets_Type = Counter64
_CtpcRxDuplicatePackets_Object = MibTableColumn
ctpcRxDuplicatePackets = _CtpcRxDuplicatePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 17),
    _CtpcRxDuplicatePackets_Type()
)
ctpcRxDuplicatePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxDuplicatePackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxDuplicatePackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxDuplicatePackets.setDescription("This object specifies the number duplicated packets received by a stream source.")
_CtpcRxLatePackets_Type = Counter64
_CtpcRxLatePackets_Object = MibTableColumn
ctpcRxLatePackets = _CtpcRxLatePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 18),
    _CtpcRxLatePackets_Type()
)
ctpcRxLatePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxLatePackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxLatePackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxLatePackets.setDescription("This object specifies the number late packets received by a stream source.")
_CtpcRxIDRPackets_Type = Counter64
_CtpcRxIDRPackets_Object = MibTableColumn
ctpcRxIDRPackets = _CtpcRxIDRPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 19),
    _CtpcRxIDRPackets_Type()
)
ctpcRxIDRPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxIDRPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxIDRPackets.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxIDRPackets.setDescription("This object specifies the number of IDR packets received by a stream source.")
_CtpcRxShapingWindow_Type = Gauge32
_CtpcRxShapingWindow_Object = MibTableColumn
ctpcRxShapingWindow = _CtpcRxShapingWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 20),
    _CtpcRxShapingWindow_Type()
)
ctpcRxShapingWindow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxShapingWindow.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxShapingWindow.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcRxShapingWindow.setDescription("This object specifies the time span between the last video packet and first video packet of a received video frame. This object is only applicable for video stream type.")
_CtpcRxCallAuthFailure_Type = Counter64
_CtpcRxCallAuthFailure_Object = MibTableColumn
ctpcRxCallAuthFailure = _CtpcRxCallAuthFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 21),
    _CtpcRxCallAuthFailure_Type()
)
ctpcRxCallAuthFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCallAuthFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCallAuthFailure.setUnits("packets")
if mibBuilder.loadTexts:
    ctpcRxCallAuthFailure.setDescription("This object specifies the number of authenticated packets for which verification failed.")
_CtpcAvgPeriodJitter_Type = Unsigned64
_CtpcAvgPeriodJitter_Object = MibTableColumn
ctpcAvgPeriodJitter = _CtpcAvgPeriodJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 22),
    _CtpcAvgPeriodJitter_Type()
)
ctpcAvgPeriodJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcAvgPeriodJitter.setStatus("current")
if mibBuilder.loadTexts:
    ctpcAvgPeriodJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcAvgPeriodJitter.setDescription("This object specifies the average jitter of a stream source for a Telepresence call from the most recent sample period specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")
_CtpcAvgCallJitter_Type = Unsigned64
_CtpcAvgCallJitter_Object = MibTableColumn
ctpcAvgCallJitter = _CtpcAvgCallJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 23),
    _CtpcAvgCallJitter_Type()
)
ctpcAvgCallJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcAvgCallJitter.setStatus("current")
if mibBuilder.loadTexts:
    ctpcAvgCallJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcAvgCallJitter.setDescription("This object specifies the average jitter of a stream source for a Telepresence call among all the sample periods specified in ctpcSamplePeriod.")
_CtpcMaxPeriodJitter_Type = Unsigned64
_CtpcMaxPeriodJitter_Object = MibTableColumn
ctpcMaxPeriodJitter = _CtpcMaxPeriodJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 24),
    _CtpcMaxPeriodJitter_Type()
)
ctpcMaxPeriodJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxPeriodJitter.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxPeriodJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcMaxPeriodJitter.setDescription("This object specifies the maximum jitter of a stream source for a Telepresence call for any sample period specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")
_CtpcMaxCallJitter_Type = Unsigned64
_CtpcMaxCallJitter_Object = MibTableColumn
ctpcMaxCallJitter = _CtpcMaxCallJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 25),
    _CtpcMaxCallJitter_Type()
)
ctpcMaxCallJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxCallJitter.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxCallJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ctpcMaxCallJitter.setDescription("This object specifies the maximum average jitter of a stream source for a Telepresence call among all the sample periods specified in ctpcSamplePeriod.")
_CtpcMaxCallJitterRecTime_Type = Unsigned32
_CtpcMaxCallJitterRecTime_Object = MibTableColumn
ctpcMaxCallJitterRecTime = _CtpcMaxCallJitterRecTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 26),
    _CtpcMaxCallJitterRecTime_Type()
)
ctpcMaxCallJitterRecTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMaxCallJitterRecTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMaxCallJitterRecTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcMaxCallJitterRecTime.setDescription("This object specifies the elapsed time since the call is established when the maximum jitter of a stream source is recorded.")
_CtpcTxCodec_Type = CtpcCodecType
_CtpcTxCodec_Object = MibTableColumn
ctpcTxCodec = _CtpcTxCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 27),
    _CtpcTxCodec_Type()
)
ctpcTxCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxCodec.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxCodec.setDescription("This object specifies the transmitted media codec type of a stream source.")
_CtpcTxFrameRate_Type = Unsigned32
_CtpcTxFrameRate_Object = MibTableColumn
ctpcTxFrameRate = _CtpcTxFrameRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 28),
    _CtpcTxFrameRate_Type()
)
ctpcTxFrameRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxFrameRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxFrameRate.setUnits("millifps")
if mibBuilder.loadTexts:
    ctpcTxFrameRate.setDescription("This object specifies the transmitted frame rate of a stream source.")
_CtpcRxCodec_Type = CtpcCodecType
_CtpcRxCodec_Object = MibTableColumn
ctpcRxCodec = _CtpcRxCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 29),
    _CtpcRxCodec_Type()
)
ctpcRxCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCodec.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCodec.setDescription("This object specifies the received media codec type of a stream source.")
_CtpcRxFrameRate_Type = Unsigned32
_CtpcRxFrameRate_Object = MibTableColumn
ctpcRxFrameRate = _CtpcRxFrameRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 30),
    _CtpcRxFrameRate_Type()
)
ctpcRxFrameRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxFrameRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxFrameRate.setUnits("millifps")
if mibBuilder.loadTexts:
    ctpcRxFrameRate.setDescription("This object specifies the received frame rate of a stream source.")


class _CtpcTxVideoHorzPixels_Type(Gauge32):
    """Custom type ctpcTxVideoHorzPixels based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CtpcTxVideoHorzPixels_Type.__name__ = "Gauge32"
_CtpcTxVideoHorzPixels_Object = MibTableColumn
ctpcTxVideoHorzPixels = _CtpcTxVideoHorzPixels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 31),
    _CtpcTxVideoHorzPixels_Type()
)
ctpcTxVideoHorzPixels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxVideoHorzPixels.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxVideoHorzPixels.setUnits("pixels")
if mibBuilder.loadTexts:
    ctpcTxVideoHorzPixels.setDescription("This object specifies the number of horizontal pixels in the outgoing video stream. When a call is terminated, the value will be the last recorded number of horizontal pixels for the outgoing video stream.")


class _CtpcTxVideoVertPixels_Type(Gauge32):
    """Custom type ctpcTxVideoVertPixels based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CtpcTxVideoVertPixels_Type.__name__ = "Gauge32"
_CtpcTxVideoVertPixels_Object = MibTableColumn
ctpcTxVideoVertPixels = _CtpcTxVideoVertPixels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 32),
    _CtpcTxVideoVertPixels_Type()
)
ctpcTxVideoVertPixels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxVideoVertPixels.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxVideoVertPixels.setUnits("pixels")
if mibBuilder.loadTexts:
    ctpcTxVideoVertPixels.setDescription("This object specifies the number of vertical pixels in the outgoing video stream. When a call is terminated, the value will be the last recorded number of vertical pixels for the outgoing video stream.")


class _CtpcRxVideoHorzPixels_Type(Gauge32):
    """Custom type ctpcRxVideoHorzPixels based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CtpcRxVideoHorzPixels_Type.__name__ = "Gauge32"
_CtpcRxVideoHorzPixels_Object = MibTableColumn
ctpcRxVideoHorzPixels = _CtpcRxVideoHorzPixels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 33),
    _CtpcRxVideoHorzPixels_Type()
)
ctpcRxVideoHorzPixels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxVideoHorzPixels.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxVideoHorzPixels.setUnits("pixels")
if mibBuilder.loadTexts:
    ctpcRxVideoHorzPixels.setDescription("This object specifies the number of horizontal pixels in the incoming video stream. When a call is terminated, the value will be the last recorded number of horizontal pixels for the incoming video stream.")


class _CtpcRxVideoVertPixels_Type(Gauge32):
    """Custom type ctpcRxVideoVertPixels based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CtpcRxVideoVertPixels_Type.__name__ = "Gauge32"
_CtpcRxVideoVertPixels_Object = MibTableColumn
ctpcRxVideoVertPixels = _CtpcRxVideoVertPixels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 34),
    _CtpcRxVideoVertPixels_Type()
)
ctpcRxVideoVertPixels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxVideoVertPixels.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxVideoVertPixels.setUnits("pixels")
if mibBuilder.loadTexts:
    ctpcRxVideoVertPixels.setDescription("This object specifies the number of vertical pixels in the incoming video streams. When a call is terminated, the value will be the last recorded number of vertical pixels for the incoming video stream.")
_CtpcTxCallBitRate_Type = Gauge32
_CtpcTxCallBitRate_Object = MibTableColumn
ctpcTxCallBitRate = _CtpcTxCallBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 35),
    _CtpcTxCallBitRate_Type()
)
ctpcTxCallBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxCallBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxCallBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    ctpcTxCallBitRate.setDescription("This object indicates the bit rate transmitted from a stream source.")
_CtpcTxPeriodBitRate_Type = Gauge32
_CtpcTxPeriodBitRate_Object = MibTableColumn
ctpcTxPeriodBitRate = _CtpcTxPeriodBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 36),
    _CtpcTxPeriodBitRate_Type()
)
ctpcTxPeriodBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcTxPeriodBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcTxPeriodBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    ctpcTxPeriodBitRate.setDescription("This object indicates the bit rate transmitted from a stream source within the last sample period that specified in ctpcSamplePeriod.")
_CtpcRxCallBitRate_Type = Gauge32
_CtpcRxCallBitRate_Object = MibTableColumn
ctpcRxCallBitRate = _CtpcRxCallBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 37),
    _CtpcRxCallBitRate_Type()
)
ctpcRxCallBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxCallBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxCallBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    ctpcRxCallBitRate.setDescription("This object indicates the bit rate received from a stream source.")
_CtpcRxPeriodBitRate_Type = Gauge32
_CtpcRxPeriodBitRate_Object = MibTableColumn
ctpcRxPeriodBitRate = _CtpcRxPeriodBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 38),
    _CtpcRxPeriodBitRate_Type()
)
ctpcRxPeriodBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxPeriodBitRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxPeriodBitRate.setUnits("Kbps")
if mibBuilder.loadTexts:
    ctpcRxPeriodBitRate.setDescription("This object indicates the bit rate received from a stream source within the last sample period that specified in ctpcSamplePeriod.")


class _CtpcRxMaxPeriodLostPackets_Type(Gauge32):
    """Custom type ctpcRxMaxPeriodLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcRxMaxPeriodLostPackets_Type.__name__ = "Gauge32"
_CtpcRxMaxPeriodLostPackets_Object = MibTableColumn
ctpcRxMaxPeriodLostPackets = _CtpcRxMaxPeriodLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 39),
    _CtpcRxMaxPeriodLostPackets_Type()
)
ctpcRxMaxPeriodLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxMaxPeriodLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxMaxPeriodLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcRxMaxPeriodLostPackets.setDescription("This object indicates the maximum micropercent of packets failed to reach a stream source within the last sample period that specified in ctpcSamplePeriod. When a call is terminated, the value will be reset to '0'.")


class _CtpcRxMaxCallLostPackets_Type(Gauge32):
    """Custom type ctpcRxMaxCallLostPackets based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000000),
    )


_CtpcRxMaxCallLostPackets_Type.__name__ = "Gauge32"
_CtpcRxMaxCallLostPackets_Object = MibTableColumn
ctpcRxMaxCallLostPackets = _CtpcRxMaxCallLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 40),
    _CtpcRxMaxCallLostPackets_Type()
)
ctpcRxMaxCallLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPackets.setUnits("micropercent")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPackets.setDescription("This object indicates the maximum micropercent of packets failed to reach a stream source for the duration of a call.")
_CtpcRxMaxCallLostPacketsRecTime_Type = Gauge32
_CtpcRxMaxCallLostPacketsRecTime_Object = MibTableColumn
ctpcRxMaxCallLostPacketsRecTime = _CtpcRxMaxCallLostPacketsRecTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 4, 10, 1, 41),
    _CtpcRxMaxCallLostPacketsRecTime_Type()
)
ctpcRxMaxCallLostPacketsRecTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPacketsRecTime.setStatus("current")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPacketsRecTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctpcRxMaxCallLostPacketsRecTime.setDescription("This object indicates the elapsed time since the call is established when the maximum packet loss of a call is recorded.")
_CtpcStatEventHistory_ObjectIdentity = ObjectIdentity
ctpcStatEventHistory = _CtpcStatEventHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5)
)


class _CtpcStatEventHistTableSize_Type(Unsigned32):
    """Custom type ctpcStatEventHistTableSize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CtpcStatEventHistTableSize_Type.__name__ = "Unsigned32"
_CtpcStatEventHistTableSize_Object = MibScalar
ctpcStatEventHistTableSize = _CtpcStatEventHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 1),
    _CtpcStatEventHistTableSize_Type()
)
ctpcStatEventHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcStatEventHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventHistTableSize.setDescription("This object specifies the number of entries that the ctpcStatEventHistoryTable can contain. When the capacity of the ctpcStatEventHistoryTable has reached, the value specified by this object, then the agent deletes the oldest entry in order to accommodate the new entry. A value of '0' prevents any history from being retained.")


class _CtpcStatEventHistLastIndex_Type(Unsigned32):
    """Custom type ctpcStatEventHistLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CtpcStatEventHistLastIndex_Type.__name__ = "Unsigned32"
_CtpcStatEventHistLastIndex_Object = MibScalar
ctpcStatEventHistLastIndex = _CtpcStatEventHistLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 2),
    _CtpcStatEventHistLastIndex_Type()
)
ctpcStatEventHistLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatEventHistLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventHistLastIndex.setDescription("This object specifies the value of the ctpcStatEventHistIndex object corresponding to the last entry added to the table by the agent. If the management client uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CtpcStatEventHistoryTable_Object = MibTable
ctpcStatEventHistoryTable = _CtpcStatEventHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3)
)
if mibBuilder.loadTexts:
    ctpcStatEventHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventHistoryTable.setDescription("This table contains a history of Telepresence call monitoring thresholds crossed events. After management system initialization (i.e. when sysUpTime is reset to zero), this table records all notifications until it reaches its capacity specified in ctpcStatEventHistTableSize. Thereafter, it remains full by retaining the most recent notifications.")
_CtpcStatEventHistoryEntry_Object = MibTableRow
ctpcStatEventHistoryEntry = _CtpcStatEventHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1)
)
ctpcStatEventHistoryEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventHistoryIndex"),
)
if mibBuilder.loadTexts:
    ctpcStatEventHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventHistoryEntry.setDescription("An entry contains information about a Telepresence call monitoring threshold crossed event.")


class _CtpcStatEventHistoryIndex_Type(Unsigned32):
    """Custom type ctpcStatEventHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpcStatEventHistoryIndex_Type.__name__ = "Unsigned32"
_CtpcStatEventHistoryIndex_Object = MibTableColumn
ctpcStatEventHistoryIndex = _CtpcStatEventHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1, 1),
    _CtpcStatEventHistoryIndex_Type()
)
ctpcStatEventHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcStatEventHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventHistoryIndex.setDescription("A unique non-zero integer value that identifies a row in this table. The value of this table starts from '1' and monotonically increases for each threshold crossed event received by the agent. If the value of this object is '4294967295', the agent will reset it to '1' upon receiving the next event.")
_CtpcStatEventMonObjectInst_Type = VariablePointer
_CtpcStatEventMonObjectInst_Object = MibTableColumn
ctpcStatEventMonObjectInst = _CtpcStatEventMonObjectInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1, 2),
    _CtpcStatEventMonObjectInst_Type()
)
ctpcStatEventMonObjectInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatEventMonObjectInst.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventMonObjectInst.setDescription("This object specifies a complete OID of a monitoring object which was crossed. For example, the OID of ctpcAvgPeriodLatency.1.video would represent video latency of a call with call index '1' crossed the threshold set by the corresponding ctpcStatMonitoredEntry.")
_CtpcStatEventCrossedValue_Type = Unsigned64
_CtpcStatEventCrossedValue_Object = MibTableColumn
ctpcStatEventCrossedValue = _CtpcStatEventCrossedValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1, 3),
    _CtpcStatEventCrossedValue_Type()
)
ctpcStatEventCrossedValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatEventCrossedValue.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventCrossedValue.setDescription("This object specifies the value of monitoring object when the threshold was crossed.")
_CtpcStatEventCrossedType_Type = CtpcStatThreshCrossedType
_CtpcStatEventCrossedType_Object = MibTableColumn
ctpcStatEventCrossedType = _CtpcStatEventCrossedType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1, 4),
    _CtpcStatEventCrossedType_Type()
)
ctpcStatEventCrossedType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatEventCrossedType.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventCrossedType.setDescription("This object specifies the type of threshold which was crossed and thereby triggered this event.")
_CtpcStatEventTimeStamp_Type = TimeTicks
_CtpcStatEventTimeStamp_Object = MibTableColumn
ctpcStatEventTimeStamp = _CtpcStatEventTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 5, 3, 1, 5),
    _CtpcStatEventTimeStamp_Type()
)
ctpcStatEventTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcStatEventTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ctpcStatEventTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the notification was generated.")
_CtpcMgmtSysConnEventHistory_ObjectIdentity = ObjectIdentity
ctpcMgmtSysConnEventHistory = _CtpcMgmtSysConnEventHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6)
)


class _CtpcMgmtSysConnEventHistTableSize_Type(Unsigned32):
    """Custom type ctpcMgmtSysConnEventHistTableSize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CtpcMgmtSysConnEventHistTableSize_Type.__name__ = "Unsigned32"
_CtpcMgmtSysConnEventHistTableSize_Object = MibScalar
ctpcMgmtSysConnEventHistTableSize = _CtpcMgmtSysConnEventHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 1),
    _CtpcMgmtSysConnEventHistTableSize_Type()
)
ctpcMgmtSysConnEventHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistTableSize.setDescription("This object specifies the number of entries that the ctpcMgmtSysConnEventHistoryTable can contain. When the capacity of the ctpcMgmtSysConnEventHistoryTable has reached, the value specified by this object, then the agent deletes the oldest entry in order to accommodate the new entry. A value of '0' prevents any history from being retained. Some agents restrict the maximum value of this object to be less than 500.")


class _CtpcMgmtSysConnEventHistLastIndex_Type(Unsigned32):
    """Custom type ctpcMgmtSysConnEventHistLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CtpcMgmtSysConnEventHistLastIndex_Type.__name__ = "Unsigned32"
_CtpcMgmtSysConnEventHistLastIndex_Object = MibScalar
ctpcMgmtSysConnEventHistLastIndex = _CtpcMgmtSysConnEventHistLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 2),
    _CtpcMgmtSysConnEventHistLastIndex_Type()
)
ctpcMgmtSysConnEventHistLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistLastIndex.setDescription("This object specifies the value of the ctpcMgmtSysConnEventHistIndex object corresponding to the last entry added to the table by the agent. If the management client uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CtpcMgmtSysConnEventHistoryTable_Object = MibTable
ctpcMgmtSysConnEventHistoryTable = _CtpcMgmtSysConnEventHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3)
)
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryTable.setDescription("This table contains a history of call management system connection state changes. After management system initialization (i.e. when sysUpTime is reset to zero), this table records all notifications until it reaches its capacity specified in ctpcMgmtSysConnEventHistTableSize. Thereafter, it remains full by retaining the most recent notifications.")
_CtpcMgmtSysConnEventHistoryEntry_Object = MibTableRow
ctpcMgmtSysConnEventHistoryEntry = _CtpcMgmtSysConnEventHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3, 1)
)
ctpcMgmtSysConnEventHistoryEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventHistoryIndex"),
)
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryEntry.setDescription("An entry contains information about a call management system connection state change event.")


class _CtpcMgmtSysConnEventHistoryIndex_Type(Unsigned32):
    """Custom type ctpcMgmtSysConnEventHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpcMgmtSysConnEventHistoryIndex_Type.__name__ = "Unsigned32"
_CtpcMgmtSysConnEventHistoryIndex_Object = MibTableColumn
ctpcMgmtSysConnEventHistoryIndex = _CtpcMgmtSysConnEventHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3, 1, 1),
    _CtpcMgmtSysConnEventHistoryIndex_Type()
)
ctpcMgmtSysConnEventHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventHistoryIndex.setDescription("A unique non-zero integer value that identifies a row in this table. The value of this table starts from '1' and monotonically increases for each management system connection event received by the agent. If the value of this object is '4294967295', the agent will reset it to '1' upon receiving the next event.")
_CtpcMgmtSysConnEventStatus_Type = CtpcMgmtSysConnStatusCode
_CtpcMgmtSysConnEventStatus_Object = MibTableColumn
ctpcMgmtSysConnEventStatus = _CtpcMgmtSysConnEventStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3, 1, 2),
    _CtpcMgmtSysConnEventStatus_Type()
)
ctpcMgmtSysConnEventStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventStatus.setDescription("This object specifies a call management system connection state when the event happened.")
_CtpcMgmtSysConnEventSIPRespCode_Type = Unsigned32
_CtpcMgmtSysConnEventSIPRespCode_Object = MibTableColumn
ctpcMgmtSysConnEventSIPRespCode = _CtpcMgmtSysConnEventSIPRespCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3, 1, 3),
    _CtpcMgmtSysConnEventSIPRespCode_Type()
)
ctpcMgmtSysConnEventSIPRespCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventSIPRespCode.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventSIPRespCode.setReference("RFC 3261, section 21")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventSIPRespCode.setDescription("This object specifies SIP response code from call management system when the event happened.")
_CtpcMgmtSysConnEventTimeStamp_Type = TimeTicks
_CtpcMgmtSysConnEventTimeStamp_Object = MibTableColumn
ctpcMgmtSysConnEventTimeStamp = _CtpcMgmtSysConnEventTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 1, 6, 3, 1, 4),
    _CtpcMgmtSysConnEventTimeStamp_Type()
)
ctpcMgmtSysConnEventTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the notification was generated.")
_CiscoTelepresenceCallMIBConform_ObjectIdentity = ObjectIdentity
ciscoTelepresenceCallMIBConform = _CiscoTelepresenceCallMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2)
)
_CiscoTpCallMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTpCallMIBCompliances = _CiscoTpCallMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1)
)
_CiscoTpCallMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTpCallMIBGroups = _CiscoTpCallMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2)
)

# Managed Objects groups

ciscoTpCallConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 1)
)
ciscoTpCallConfigurationGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatNotifyEnable"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnNotifyEnable"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatMonitoredUnit"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatRisingThreshold"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatFallingThreshold"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatStartupAlarm"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatMonitoredStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpCallConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallConfigurationGroup.setDescription("A collection of objects providing the call event monitoring and notification configuration.")

ciscoTpCallInformationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 2)
)
ciscoTpCallInformationGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcLocalDirNum"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcLocalAddrType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcLocalAddr"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcActiveMgmtSysIndex"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMode"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddrType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddr"))
)
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroup.setDescription("A collection of objects providing call management system information as well as system caller ID information.")

ciscoTpCallStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 3)
)
ciscoTpCallStatisticsGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatOverallCalls"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatOverallCallTime"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatTotalCalls"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatTotalCallTime"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcSamplePeriod"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTableSize"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTableLastIndex"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRemoteDirNum"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcLocalSIPCallId"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxDestAddrType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxDestAddr"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStartDateAndTime"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcDuration"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcSecurity"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcDirection"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcState"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcInitialBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcLatestBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRowStatus"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcAvgPeriodLatency"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcAvgCallLatency"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxPeriodLatency"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxCallLatency"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxCallLatencyRecTime"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxActive"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxTotalBytes"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxTotalPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxPeriodLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxCallLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxIDRPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxShapingWindow"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxActive"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxTotalBytes"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxTotalPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxPeriodLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCallLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxOutOfOrderPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxDuplicatePackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxLatePackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxIDRPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxShapingWindow"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCallAuthFailure"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcAvgPeriodJitter"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcAvgCallJitter"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxPeriodJitter"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxCallJitter"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMaxCallJitterRecTime"))
)
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroup.setDescription("A collection of objects providing Telepresence call's statistical information.")

ciscoTpCallEventHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 4)
)
ciscoTpCallEventHistoryGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventHistTableSize"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventHistLastIndex"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventMonObjectInst"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventCrossedValue"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventCrossedType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoTpCallEventHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallEventHistoryGroup.setDescription("A collection of objects providing Telepresence call monitoring crossed event information.")

ciscoTpCallMgmtSysConnEventHistGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 6)
)
ciscoTpCallMgmtSysConnEventHistGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventHistTableSize"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventHistLastIndex"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventStatus"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventSIPRespCode"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMgmtSysConnEventHistGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallMgmtSysConnEventHistGroup.setDescription("A collection of objects providing call management system connection changes event information.")

ciscoTpCallInformationGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 7)
)
ciscoTpCallInformationGroupSup1.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnStatus"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysSIPRespCode"))
)
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroupSup1.setDescription("A supplemental group of ciscoTpCallInformationGroup.")

ciscoTpCallStatisticsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 8)
)
ciscoTpCallStatisticsGroupSup1.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcAttributes"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRemoteDevice"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxCodec"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxFrameRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCodec"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxFrameRate"))
)
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup1.setDescription("A supplemental group of ciscoTpCallStatisticsGroup.")

ciscoTpCallStatisticsGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 10)
)
ciscoTpCallStatisticsGroupSup2.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcCallTermReason"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMediaSrcPort"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMediaDestPort"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxVideoHorzPixels"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxVideoVertPixels"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxVideoHorzPixels"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxVideoVertPixels"))
)
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup2.setDescription("A supplemental group of ciscoTpCallStatisticsGroup.")

ciscoTpCallStatisticsGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 11)
)
ciscoTpCallStatisticsGroupSup3.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxCallBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxPeriodBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCallBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxPeriodBitRate"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxMaxPeriodLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxMaxCallLostPackets"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxMaxCallLostPacketsRecTime"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxDscpTelepresenceConfigured"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcTxDscpAudioConfigured"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxDscpCurrent"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxDscpPrevious"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCoSCurrent"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcRxCoSPrevious"))
)
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallStatisticsGroupSup3.setDescription("A supplemental group of ciscoTpCallStatisticsGroup.")

ciscoTpCallInformationGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 12)
)
ciscoTpCallInformationGroupSup2.setObjects(
    ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcExtNumberMask")
)
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpCallInformationGroupSup2.setDescription("A supplemental group of ciscoTpCallInformationGroup.")


# Notification objects

ctpcMgmtSysConnFailNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 0, 1)
)
ctpcMgmtSysConnFailNotification.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddrType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddr"))
)
if mibBuilder.loadTexts:
    ctpcMgmtSysConnFailNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ctpcMgmtSysConnFailNotification.setDescription("This notification is sent when a call management system connection failure occurs. This notification is deprecated in favor of ctpcMgmtSysConnEventNotification. ctpcMgmtSysConnFailNotification object is superseded by ctpcMgmtSysConnEventNotification.")

ctpcStatNotificaion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 0, 2)
)
ctpcStatNotificaion.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventMonObjectInst"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventCrossedValue"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatEventCrossedType"))
)
if mibBuilder.loadTexts:
    ctpcStatNotificaion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctpcStatNotificaion.setDescription("This notification is sent when a call monitoring threshold is crossed.")

ctpcMgmtSysConnEventNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 0, 3)
)
ctpcMgmtSysConnEventNotification.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddrType"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysAddr"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnStatus"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysSIPRespCode"))
)
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctpcMgmtSysConnEventNotification.setDescription("This notification is sent when a call management system connection state change occurs.")


# Notifications groups

ciscoTpCallNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 5)
)
ciscoTpCallNotificationGroup.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnFailNotification"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatNotificaion"))
)
if mibBuilder.loadTexts:
    ciscoTpCallNotificationGroup.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoTpCallNotificationGroup.setDescription("A collection of event notifications. This ciscoTpCallNotificationGroup object is not used any more.")

ciscoTpCallNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 2, 9)
)
ciscoTpCallNotificationGroupRev1.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ctpcMgmtSysConnEventNotification"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ctpcStatNotificaion"))
)
if mibBuilder.loadTexts:
    ciscoTpCallNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTpCallNotificationGroupRev1.setDescription("A collection of event notifications.")


# Agent capabilities


# Module compliance

ciscoTpCallMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 1)
)
ciscoTpCallMIBCompliance.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")

ciscoTpCallMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 2)
)
ciscoTpCallMIBComplianceRev1.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallMgmtSysConnEventHistGroup"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")

ciscoTpCallMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 3)
)
ciscoTpCallMIBComplianceRev2.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallMgmtSysConnEventHistGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallNotificationGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")

ciscoTpCallMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 4)
)
ciscoTpCallMIBComplianceRev3.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup3"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallMgmtSysConnEventHistGroup"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")

ciscoTpCallMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 5)
)
ciscoTpCallMIBComplianceRev4.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup3"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallMgmtSysConnEventHistGroup"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")

ciscoTpCallMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 644, 2, 1, 6)
)
ciscoTpCallMIBComplianceRev5.setObjects(
      *(("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallInformationGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup2"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallStatisticsGroupSup3"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallNotificationGroupRev1"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallConfigurationGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-CALL-MIB", "ciscoTpCallMgmtSysConnEventHistGroup"))
)
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTpCallMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco Telepresence Call MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TELEPRESENCE-CALL-MIB",
    **{"CtpcE164Address": CtpcE164Address,
       "CtpcStreamMediaType": CtpcStreamMediaType,
       "CtpcStreamSourceType": CtpcStreamSourceType,
       "CtpcStateCode": CtpcStateCode,
       "CtpcStatMonitoredAttribute": CtpcStatMonitoredAttribute,
       "CtpcStatMonitoredAttributeUnit": CtpcStatMonitoredAttributeUnit,
       "CtpcStatAlarmMode": CtpcStatAlarmMode,
       "CtpcStatThreshCrossedType": CtpcStatThreshCrossedType,
       "CtpcAttributes": CtpcAttributes,
       "CtpcRemoteDeviceType": CtpcRemoteDeviceType,
       "CtpcCodecType": CtpcCodecType,
       "CtpcMgmtSysConnStatusCode": CtpcMgmtSysConnStatusCode,
       "CtpcCallTerminationCode": CtpcCallTerminationCode,
       "ciscoTelepresenceCallMIB": ciscoTelepresenceCallMIB,
       "ciscoTelepresenceCallMIBNotifs": ciscoTelepresenceCallMIBNotifs,
       "ctpcMgmtSysConnFailNotification": ctpcMgmtSysConnFailNotification,
       "ctpcStatNotificaion": ctpcStatNotificaion,
       "ctpcMgmtSysConnEventNotification": ctpcMgmtSysConnEventNotification,
       "ciscoTelepresenceCallMIBObjects": ciscoTelepresenceCallMIBObjects,
       "ctpcObjects": ctpcObjects,
       "ctpcStatNotifyEnable": ctpcStatNotifyEnable,
       "ctpcMgmtSysConnNotifyEnable": ctpcMgmtSysConnNotifyEnable,
       "ctpcInfoObjects": ctpcInfoObjects,
       "ctpcLocalAddrType": ctpcLocalAddrType,
       "ctpcLocalAddr": ctpcLocalAddr,
       "ctpcLocalDirNumTable": ctpcLocalDirNumTable,
       "ctpcLocalDirNumEntry": ctpcLocalDirNumEntry,
       "ctpcLocalDirNumIndex": ctpcLocalDirNumIndex,
       "ctpcLocalDirNum": ctpcLocalDirNum,
       "ctpcExtNumberMask": ctpcExtNumberMask,
       "ctpcMode": ctpcMode,
       "ctpcActiveMgmtSysIndex": ctpcActiveMgmtSysIndex,
       "ctpcMgmtSysTable": ctpcMgmtSysTable,
       "ctpcMgmtSysEntry": ctpcMgmtSysEntry,
       "ctpcMgmtSysIndex": ctpcMgmtSysIndex,
       "ctpcMgmtSysAddrType": ctpcMgmtSysAddrType,
       "ctpcMgmtSysAddr": ctpcMgmtSysAddr,
       "ctpcMgmtSysConnStatus": ctpcMgmtSysConnStatus,
       "ctpcMgmtSysSIPRespCode": ctpcMgmtSysSIPRespCode,
       "ctpcTxDscpTelepresenceConfigured": ctpcTxDscpTelepresenceConfigured,
       "ctpcTxDscpAudioConfigured": ctpcTxDscpAudioConfigured,
       "ctpcStatMonitorObjects": ctpcStatMonitorObjects,
       "ctpcStatMonitoredTable": ctpcStatMonitoredTable,
       "ctpcStatMonitoredEntry": ctpcStatMonitoredEntry,
       "ctpcStatMonitoredType": ctpcStatMonitoredType,
       "ctpcStatMonitoredStreamType": ctpcStatMonitoredStreamType,
       "ctpcStatMonitoredUnit": ctpcStatMonitoredUnit,
       "ctpcStatRisingThreshold": ctpcStatRisingThreshold,
       "ctpcStatFallingThreshold": ctpcStatFallingThreshold,
       "ctpcStatStartupAlarm": ctpcStatStartupAlarm,
       "ctpcStatMonitoredStatus": ctpcStatMonitoredStatus,
       "ctpcStatObjects": ctpcStatObjects,
       "ctpcStatOverallCalls": ctpcStatOverallCalls,
       "ctpcStatOverallCallTime": ctpcStatOverallCallTime,
       "ctpcStatTotalCalls": ctpcStatTotalCalls,
       "ctpcStatTotalCallTime": ctpcStatTotalCallTime,
       "ctpcSamplePeriod": ctpcSamplePeriod,
       "ctpcTableSize": ctpcTableSize,
       "ctpcTableLastIndex": ctpcTableLastIndex,
       "ctpcTable": ctpcTable,
       "ctpcEntry": ctpcEntry,
       "ctpcIndex": ctpcIndex,
       "ctpcRemoteDirNum": ctpcRemoteDirNum,
       "ctpcLocalSIPCallId": ctpcLocalSIPCallId,
       "ctpcTxDestAddrType": ctpcTxDestAddrType,
       "ctpcTxDestAddr": ctpcTxDestAddr,
       "ctpcStartDateAndTime": ctpcStartDateAndTime,
       "ctpcDuration": ctpcDuration,
       "ctpcType": ctpcType,
       "ctpcSecurity": ctpcSecurity,
       "ctpcDirection": ctpcDirection,
       "ctpcState": ctpcState,
       "ctpcInitialBitRate": ctpcInitialBitRate,
       "ctpcLatestBitRate": ctpcLatestBitRate,
       "ctpcRowStatus": ctpcRowStatus,
       "ctpcAttributes": ctpcAttributes,
       "ctpcRemoteDevice": ctpcRemoteDevice,
       "ctpcCallTermReason": ctpcCallTermReason,
       "ctpcStatStreamTypeTable": ctpcStatStreamTypeTable,
       "ctpcStatStreamTypeEntry": ctpcStatStreamTypeEntry,
       "ctpcStreamType": ctpcStreamType,
       "ctpcAvgPeriodLatency": ctpcAvgPeriodLatency,
       "ctpcAvgCallLatency": ctpcAvgCallLatency,
       "ctpcMaxPeriodLatency": ctpcMaxPeriodLatency,
       "ctpcMaxCallLatency": ctpcMaxCallLatency,
       "ctpcMaxCallLatencyRecTime": ctpcMaxCallLatencyRecTime,
       "ctpcMediaSrcPort": ctpcMediaSrcPort,
       "ctpcMediaDestPort": ctpcMediaDestPort,
       "ctpcRxDscpCurrent": ctpcRxDscpCurrent,
       "ctpcRxDscpPrevious": ctpcRxDscpPrevious,
       "ctpcRxCoSCurrent": ctpcRxCoSCurrent,
       "ctpcRxCoSPrevious": ctpcRxCoSPrevious,
       "ctpcStatStreamSourceTable": ctpcStatStreamSourceTable,
       "ctpcStatStreamSourceEntry": ctpcStatStreamSourceEntry,
       "ctpcStreamSource": ctpcStreamSource,
       "ctpcTxActive": ctpcTxActive,
       "ctpcTxTotalBytes": ctpcTxTotalBytes,
       "ctpcTxTotalPackets": ctpcTxTotalPackets,
       "ctpcTxLostPackets": ctpcTxLostPackets,
       "ctpcTxPeriodLostPackets": ctpcTxPeriodLostPackets,
       "ctpcTxCallLostPackets": ctpcTxCallLostPackets,
       "ctpcTxIDRPackets": ctpcTxIDRPackets,
       "ctpcTxShapingWindow": ctpcTxShapingWindow,
       "ctpcRxActive": ctpcRxActive,
       "ctpcRxTotalBytes": ctpcRxTotalBytes,
       "ctpcRxTotalPackets": ctpcRxTotalPackets,
       "ctpcRxLostPackets": ctpcRxLostPackets,
       "ctpcRxPeriodLostPackets": ctpcRxPeriodLostPackets,
       "ctpcRxCallLostPackets": ctpcRxCallLostPackets,
       "ctpcRxOutOfOrderPackets": ctpcRxOutOfOrderPackets,
       "ctpcRxDuplicatePackets": ctpcRxDuplicatePackets,
       "ctpcRxLatePackets": ctpcRxLatePackets,
       "ctpcRxIDRPackets": ctpcRxIDRPackets,
       "ctpcRxShapingWindow": ctpcRxShapingWindow,
       "ctpcRxCallAuthFailure": ctpcRxCallAuthFailure,
       "ctpcAvgPeriodJitter": ctpcAvgPeriodJitter,
       "ctpcAvgCallJitter": ctpcAvgCallJitter,
       "ctpcMaxPeriodJitter": ctpcMaxPeriodJitter,
       "ctpcMaxCallJitter": ctpcMaxCallJitter,
       "ctpcMaxCallJitterRecTime": ctpcMaxCallJitterRecTime,
       "ctpcTxCodec": ctpcTxCodec,
       "ctpcTxFrameRate": ctpcTxFrameRate,
       "ctpcRxCodec": ctpcRxCodec,
       "ctpcRxFrameRate": ctpcRxFrameRate,
       "ctpcTxVideoHorzPixels": ctpcTxVideoHorzPixels,
       "ctpcTxVideoVertPixels": ctpcTxVideoVertPixels,
       "ctpcRxVideoHorzPixels": ctpcRxVideoHorzPixels,
       "ctpcRxVideoVertPixels": ctpcRxVideoVertPixels,
       "ctpcTxCallBitRate": ctpcTxCallBitRate,
       "ctpcTxPeriodBitRate": ctpcTxPeriodBitRate,
       "ctpcRxCallBitRate": ctpcRxCallBitRate,
       "ctpcRxPeriodBitRate": ctpcRxPeriodBitRate,
       "ctpcRxMaxPeriodLostPackets": ctpcRxMaxPeriodLostPackets,
       "ctpcRxMaxCallLostPackets": ctpcRxMaxCallLostPackets,
       "ctpcRxMaxCallLostPacketsRecTime": ctpcRxMaxCallLostPacketsRecTime,
       "ctpcStatEventHistory": ctpcStatEventHistory,
       "ctpcStatEventHistTableSize": ctpcStatEventHistTableSize,
       "ctpcStatEventHistLastIndex": ctpcStatEventHistLastIndex,
       "ctpcStatEventHistoryTable": ctpcStatEventHistoryTable,
       "ctpcStatEventHistoryEntry": ctpcStatEventHistoryEntry,
       "ctpcStatEventHistoryIndex": ctpcStatEventHistoryIndex,
       "ctpcStatEventMonObjectInst": ctpcStatEventMonObjectInst,
       "ctpcStatEventCrossedValue": ctpcStatEventCrossedValue,
       "ctpcStatEventCrossedType": ctpcStatEventCrossedType,
       "ctpcStatEventTimeStamp": ctpcStatEventTimeStamp,
       "ctpcMgmtSysConnEventHistory": ctpcMgmtSysConnEventHistory,
       "ctpcMgmtSysConnEventHistTableSize": ctpcMgmtSysConnEventHistTableSize,
       "ctpcMgmtSysConnEventHistLastIndex": ctpcMgmtSysConnEventHistLastIndex,
       "ctpcMgmtSysConnEventHistoryTable": ctpcMgmtSysConnEventHistoryTable,
       "ctpcMgmtSysConnEventHistoryEntry": ctpcMgmtSysConnEventHistoryEntry,
       "ctpcMgmtSysConnEventHistoryIndex": ctpcMgmtSysConnEventHistoryIndex,
       "ctpcMgmtSysConnEventStatus": ctpcMgmtSysConnEventStatus,
       "ctpcMgmtSysConnEventSIPRespCode": ctpcMgmtSysConnEventSIPRespCode,
       "ctpcMgmtSysConnEventTimeStamp": ctpcMgmtSysConnEventTimeStamp,
       "ciscoTelepresenceCallMIBConform": ciscoTelepresenceCallMIBConform,
       "ciscoTpCallMIBCompliances": ciscoTpCallMIBCompliances,
       "ciscoTpCallMIBCompliance": ciscoTpCallMIBCompliance,
       "ciscoTpCallMIBComplianceRev1": ciscoTpCallMIBComplianceRev1,
       "ciscoTpCallMIBComplianceRev2": ciscoTpCallMIBComplianceRev2,
       "ciscoTpCallMIBComplianceRev3": ciscoTpCallMIBComplianceRev3,
       "ciscoTpCallMIBComplianceRev4": ciscoTpCallMIBComplianceRev4,
       "ciscoTpCallMIBComplianceRev5": ciscoTpCallMIBComplianceRev5,
       "ciscoTpCallMIBGroups": ciscoTpCallMIBGroups,
       "ciscoTpCallConfigurationGroup": ciscoTpCallConfigurationGroup,
       "ciscoTpCallInformationGroup": ciscoTpCallInformationGroup,
       "ciscoTpCallStatisticsGroup": ciscoTpCallStatisticsGroup,
       "ciscoTpCallEventHistoryGroup": ciscoTpCallEventHistoryGroup,
       "ciscoTpCallNotificationGroup": ciscoTpCallNotificationGroup,
       "ciscoTpCallMgmtSysConnEventHistGroup": ciscoTpCallMgmtSysConnEventHistGroup,
       "ciscoTpCallInformationGroupSup1": ciscoTpCallInformationGroupSup1,
       "ciscoTpCallStatisticsGroupSup1": ciscoTpCallStatisticsGroupSup1,
       "ciscoTpCallNotificationGroupRev1": ciscoTpCallNotificationGroupRev1,
       "ciscoTpCallStatisticsGroupSup2": ciscoTpCallStatisticsGroupSup2,
       "ciscoTpCallStatisticsGroupSup3": ciscoTpCallStatisticsGroupSup3,
       "ciscoTpCallInformationGroupSup2": ciscoTpCallInformationGroupSup2}
)
