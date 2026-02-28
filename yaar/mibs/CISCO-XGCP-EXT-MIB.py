# SNMP MIB module (CISCO-XGCP-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-XGCP-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:23:17 2026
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

(CCallControlProfileIndex,
 cmgwIndex) = mibBuilder.importSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    "CCallControlProfileIndex",
    "cmgwIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CountryCodeITU,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCodeITU")

(CXgcpRetryMethod,) = mibBuilder.importSymbols(
    "CISCO-XGCP-MIB",
    "CXgcpRetryMethod")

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
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoXgcpExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325)
)
if mibBuilder.loadTexts:
    ciscoXgcpExtMIB.setRevisions(
        ("2003-01-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoXgcpExtMIB.setLastUpdated("200301300000Z")
if mibBuilder.loadTexts:
    ciscoXgcpExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoXgcpExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoXgcpExtMIB.setDescription("This MIB module is an extension to CISCO-XGCP-MIB. It defines the parameters related to the following aspects in xGCP protocols: * Default call control parameters in the local media gateway. * Provisioning specific call control profiles which can be associated with the circuits for the call establishment in the circuits. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class DtmfRelayMode(TextualConvention, Integer32):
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
        *(("dtmfRelayDisabled", 1),
          ("dtmfRelayCisco", 2),
          ("dtmfRelayNse", 3),
          ("dtmfRelayOutOfBand", 4),
          ("dtmfRelayNteGw", 5),
          ("dtmfRelayNteCa", 6),
          ("dtmfRelayInband", 7),
          ("dtmfRelayType3", 8))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines DTMF (Dual Tone Multi- Frequency) relay mode. There are a number of possible ways to relay DTMF digits over a VoIP/VoATM network: dtmfRelayDisabled - DTMF won't be detected and won't be specially treated. dtmfRelayCisco - DTMF will be sent as Cisco proprietary format in RTP (Real Time Protocol) packet. dtmfRelayNse - DTMF will be sent as NSE (Named Signalled Event) in-band (within RTP audio stream) dtmfRelayOutOfBand - DTMF detection is enabled, but the digits will not be sent on the bearer. dtmfRelayNteGw - DTMF will be sent as NTE (Named Telephony Event) configured in the local gateway. dtmfRelayNteCa - DTMF will be sent as NTE (Named Telephony Event) from the negotiation with call agent. dtmfRelayInband - DTMF will be detected and be transported over VoIP or VoATM network as voice packets. dtmfRelayType3 - DTMF digits will be detected and sent as Type 3 packets."
    if mibBuilder.loadTexts:
        reference = "RFC2833, Section 3: RTP Payload Format for Named Telephone Events"


class DtmfCodecType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dtmfCodecAll", 1),
          ("dtmfCodecLowRate", 2))
    )

    if mibBuilder.loadTexts:
        description = "DTMF (Dual Tone Multi-Frequency) will be specially handled under the specified codec rates. dtmfCodecAll - DTMF will be specially handled according to the type indicated in DtmfRelayMode under all codec rates. dtmfCodecLowRate - DTMF will be specially handled according to the type indicated in DtmfRelayMode only in lower codec rates (e.g., the rate of G.726, G.728 or G.729). "


class CxeTerminalProviderCode(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(2, 2),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents a Terminal Provider Code for non-standard facilities in telematic services. Unrecognized terminal providers are represented as empty string."
    if mibBuilder.loadTexts:
        reference = "ITU-T T.35 - Section 3.2 Terminal Provider Code"


# MIB Managed Objects in the order of their OIDs

_CxgcpExtObjects_ObjectIdentity = ObjectIdentity
cxgcpExtObjects = _CxgcpExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1)
)
_CxgcpExtConfig_ObjectIdentity = ObjectIdentity
cxgcpExtConfig = _CxgcpExtConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1)
)
_CxeCallCtrlConfigTable_Object = MibTable
cxeCallCtrlConfigTable = _CxeCallCtrlConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cxeCallCtrlConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlConfigTable.setDescription("This table contains objects used for configuring general parameters in call control default to the local media gateway in xGCP protocols. ")
_CxeCallCtrlConfigEntry_Object = MibTableRow
cxeCallCtrlConfigEntry = _CxeCallCtrlConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1)
)
cxeCallCtrlConfigEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cxeCallCtrlConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlConfigEntry.setDescription("There is one entry for each media gateway. The entry will be automatically generated when a media gateway is detected. ")


class _CxeCallCtrlControlServiceType_Type(Integer32):
    """Custom type cxeCallCtrlControlServiceType based on Integer32"""
    defaultValue = 96

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CxeCallCtrlControlServiceType_Type.__name__ = "Integer32"
_CxeCallCtrlControlServiceType_Object = MibTableColumn
cxeCallCtrlControlServiceType = _CxeCallCtrlControlServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 1),
    _CxeCallCtrlControlServiceType_Type()
)
cxeCallCtrlControlServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlControlServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlControlServiceType.setDescription("This object identifies Type Of Service (TOS) field of IP header for the control packet in VoIP application.")


class _CxeCallCtrlBearerServiceType_Type(Integer32):
    """Custom type cxeCallCtrlBearerServiceType based on Integer32"""
    defaultValue = 160

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CxeCallCtrlBearerServiceType_Type.__name__ = "Integer32"
_CxeCallCtrlBearerServiceType_Object = MibTableColumn
cxeCallCtrlBearerServiceType = _CxeCallCtrlBearerServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 2),
    _CxeCallCtrlBearerServiceType_Type()
)
cxeCallCtrlBearerServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlBearerServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlBearerServiceType.setDescription("This object identifies Type Of Service (TOS) field of IP header for the voice payload packet in VoIP application.")


class _CxeCallCtrlVoIpDtmfRelayMode_Type(DtmfRelayMode):
    """Custom type cxeCallCtrlVoIpDtmfRelayMode based on DtmfRelayMode"""
    defaultValue = 1


_CxeCallCtrlVoIpDtmfRelayMode_Type.__name__ = "DtmfRelayMode"
_CxeCallCtrlVoIpDtmfRelayMode_Object = MibTableColumn
cxeCallCtrlVoIpDtmfRelayMode = _CxeCallCtrlVoIpDtmfRelayMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 3),
    _CxeCallCtrlVoIpDtmfRelayMode_Type()
)
cxeCallCtrlVoIpDtmfRelayMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlVoIpDtmfRelayMode.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlVoIpDtmfRelayMode.setDescription("This object defines whether the DTMF (Dual Tone, Multi-Frequency) digits need to be transported to the other endpoint via NSE packets in Voice Over IP. The value of this object will be utilized when the call agent does not specify this parameter.")


class _CxeCallCtrlVoIpDtmfCodec_Type(DtmfCodecType):
    """Custom type cxeCallCtrlVoIpDtmfCodec based on DtmfCodecType"""
    defaultValue = 1


_CxeCallCtrlVoIpDtmfCodec_Type.__name__ = "DtmfCodecType"
_CxeCallCtrlVoIpDtmfCodec_Object = MibTableColumn
cxeCallCtrlVoIpDtmfCodec = _CxeCallCtrlVoIpDtmfCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 4),
    _CxeCallCtrlVoIpDtmfCodec_Type()
)
cxeCallCtrlVoIpDtmfCodec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlVoIpDtmfCodec.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlVoIpDtmfCodec.setDescription("This object identifies DTMF relay codec for VoIP. This object is not applicable if cxeCallCtrlVoIpDtmfRelay is DtmfRelayDisabled. ")


class _CxeCallCtrlVoAal2DtmfRelayMode_Type(DtmfRelayMode):
    """Custom type cxeCallCtrlVoAal2DtmfRelayMode based on DtmfRelayMode"""
    defaultValue = 1


_CxeCallCtrlVoAal2DtmfRelayMode_Type.__name__ = "DtmfRelayMode"
_CxeCallCtrlVoAal2DtmfRelayMode_Object = MibTableColumn
cxeCallCtrlVoAal2DtmfRelayMode = _CxeCallCtrlVoAal2DtmfRelayMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 5),
    _CxeCallCtrlVoAal2DtmfRelayMode_Type()
)
cxeCallCtrlVoAal2DtmfRelayMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlVoAal2DtmfRelayMode.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlVoAal2DtmfRelayMode.setDescription("This object defines whether the DTMF (Dual Tone, Multi-Frequency) digits need to be transported to the other endpoint in Voice over AAL2 packets. The value of this object will be utilized when the call agent does not specify this parameter.")


class _CxeCallCtrlVoAal2DtmfCodec_Type(DtmfCodecType):
    """Custom type cxeCallCtrlVoAal2DtmfCodec based on DtmfCodecType"""
    defaultValue = 1


_CxeCallCtrlVoAal2DtmfCodec_Type.__name__ = "DtmfCodecType"
_CxeCallCtrlVoAal2DtmfCodec_Object = MibTableColumn
cxeCallCtrlVoAal2DtmfCodec = _CxeCallCtrlVoAal2DtmfCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 6),
    _CxeCallCtrlVoAal2DtmfCodec_Type()
)
cxeCallCtrlVoAal2DtmfCodec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlVoAal2DtmfCodec.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlVoAal2DtmfCodec.setDescription("This object identifies DTMF relay CODEC for Voice over AAL2. This object is not applicable if cxeCallCtrlVoAal2DtmfRelay is DtmfRelayDisabled. ")


class _CxeCallCtrlTsePayload_Type(Integer32):
    """Custom type cxeCallCtrlTsePayload based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 200),
    )


_CxeCallCtrlTsePayload_Type.__name__ = "Integer32"
_CxeCallCtrlTsePayload_Object = MibTableColumn
cxeCallCtrlTsePayload = _CxeCallCtrlTsePayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 7),
    _CxeCallCtrlTsePayload_Type()
)
cxeCallCtrlTsePayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlTsePayload.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlTsePayload.setReference("RFC2833, 3. RTP Payload Format for Named Telephone Events")
if mibBuilder.loadTexts:
    cxeCallCtrlTsePayload.setDescription("This object identifies TSE (Telephony Signaling Events) payload type.")


class _CxeCallCtrlNetNseTimer_Type(Integer32):
    """Custom type cxeCallCtrlNetNseTimer based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 10000),
    )


_CxeCallCtrlNetNseTimer_Type.__name__ = "Integer32"
_CxeCallCtrlNetNseTimer_Object = MibTableColumn
cxeCallCtrlNetNseTimer = _CxeCallCtrlNetNseTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 8),
    _CxeCallCtrlNetNseTimer_Type()
)
cxeCallCtrlNetNseTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlNetNseTimer.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlNetNseTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cxeCallCtrlNetNseTimer.setDescription("This object identifies Network Signaling Event (NSE) timeout value.")


class _CxeCallCtrlRtcpRcvTimer_Type(Integer32):
    """Custom type cxeCallCtrlRtcpRcvTimer based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CxeCallCtrlRtcpRcvTimer_Type.__name__ = "Integer32"
_CxeCallCtrlRtcpRcvTimer_Object = MibTableColumn
cxeCallCtrlRtcpRcvTimer = _CxeCallCtrlRtcpRcvTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 9),
    _CxeCallCtrlRtcpRcvTimer_Type()
)
cxeCallCtrlRtcpRcvTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlRtcpRcvTimer.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlRtcpRcvTimer.setUnits("times")
if mibBuilder.loadTexts:
    cxeCallCtrlRtcpRcvTimer.setReference("RFC1889")
if mibBuilder.loadTexts:
    cxeCallCtrlRtcpRcvTimer.setDescription("This object identifies the number of times of Real Time Control Transport (RTCP) report interval if the media gateway has not recieved any RTCP packets from another side. The media gateway will mark another side inactive, or delete it if no RTCP packet has been received for the value of this object times the RTCP report interval.")


class _CxeCallCtrlIgnoreAal2LcoCodec_Type(TruthValue):
    """Custom type cxeCallCtrlIgnoreAal2LcoCodec based on TruthValue"""
    defaultValue = 2


_CxeCallCtrlIgnoreAal2LcoCodec_Type.__name__ = "TruthValue"
_CxeCallCtrlIgnoreAal2LcoCodec_Object = MibTableColumn
cxeCallCtrlIgnoreAal2LcoCodec = _CxeCallCtrlIgnoreAal2LcoCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 10),
    _CxeCallCtrlIgnoreAal2LcoCodec_Type()
)
cxeCallCtrlIgnoreAal2LcoCodec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlIgnoreAal2LcoCodec.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlIgnoreAal2LcoCodec.setDescription("This object defines whether to ignore the AAL2 Local Connection Option (LCO) message from the call agent or not. ")


class _CxeCallCtrlDigitMapOrder_Type(Integer32):
    """Custom type cxeCallCtrlDigitMapOrder based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dmOrderShortest", 1),
          ("dmOrderOrdered", 2))
    )


_CxeCallCtrlDigitMapOrder_Type.__name__ = "Integer32"
_CxeCallCtrlDigitMapOrder_Object = MibTableColumn
cxeCallCtrlDigitMapOrder = _CxeCallCtrlDigitMapOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 11),
    _CxeCallCtrlDigitMapOrder_Type()
)
cxeCallCtrlDigitMapOrder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlDigitMapOrder.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlDigitMapOrder.setReference("RFC2705, 2.1.5 Digit Maps")
if mibBuilder.loadTexts:
    cxeCallCtrlDigitMapOrder.setDescription("This object defines the type of digit map order. The MGC can advise and load the gateway with a digit map that correspond to the dial plan to collect the access codes, credit card numbers and other numbers requested by call control services.")


class _CxeCallCtrlT38Inhibited_Type(TruthValue):
    """Custom type cxeCallCtrlT38Inhibited based on TruthValue"""
    defaultValue = 2


_CxeCallCtrlT38Inhibited_Type.__name__ = "TruthValue"
_CxeCallCtrlT38Inhibited_Object = MibTableColumn
cxeCallCtrlT38Inhibited = _CxeCallCtrlT38Inhibited_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 12),
    _CxeCallCtrlT38Inhibited_Type()
)
cxeCallCtrlT38Inhibited.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38Inhibited.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38Inhibited.setReference("ITU-T T.38 Procedures for real-time Group 3 facsimile communicating over IP networks")
if mibBuilder.loadTexts:
    cxeCallCtrlT38Inhibited.setDescription("This object defines whether T.38 is inhibited in the media gateway or not. T.38 is a Fax Relay Protocol defined by ITU for real-time protocol for Fax over IP networks.")


class _CxeCallCtrlT38NseRspTimer_Type(Integer32):
    """Custom type cxeCallCtrlT38NseRspTimer based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 10000),
    )


_CxeCallCtrlT38NseRspTimer_Type.__name__ = "Integer32"
_CxeCallCtrlT38NseRspTimer_Object = MibTableColumn
cxeCallCtrlT38NseRspTimer = _CxeCallCtrlT38NseRspTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 13),
    _CxeCallCtrlT38NseRspTimer_Type()
)
cxeCallCtrlT38NseRspTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NseRspTimer.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NseRspTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NseRspTimer.setDescription("This object defines a timeout value for a timer. This timer is started after sending a NSE 200 while waiting for the NSE 201 acknowledgement or NSE 202 negative acknowledgement. Expiration of the timer will indicate that the request for switch to T.38 has been rejected or discarded by the far end. The initial value is 1000 ms and this value can only be set in the increments of 250 ms. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'. ")


class _CxeCallCtrlT38FecEnabled_Type(TruthValue):
    """Custom type cxeCallCtrlT38FecEnabled based on TruthValue"""
    defaultValue = 1


_CxeCallCtrlT38FecEnabled_Type.__name__ = "TruthValue"
_CxeCallCtrlT38FecEnabled_Object = MibTableColumn
cxeCallCtrlT38FecEnabled = _CxeCallCtrlT38FecEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 14),
    _CxeCallCtrlT38FecEnabled_Type()
)
cxeCallCtrlT38FecEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38FecEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38FecEnabled.setDescription("This object is used to enable the Forward Error Correction (FEC) for UDP-based fax transport. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'.")


class _CxeCallCtrlT38LsRedundancy_Type(Integer32):
    """Custom type cxeCallCtrlT38LsRedundancy based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 5),
    )


_CxeCallCtrlT38LsRedundancy_Type.__name__ = "Integer32"
_CxeCallCtrlT38LsRedundancy_Object = MibTableColumn
cxeCallCtrlT38LsRedundancy = _CxeCallCtrlT38LsRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 15),
    _CxeCallCtrlT38LsRedundancy_Type()
)
cxeCallCtrlT38LsRedundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38LsRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38LsRedundancy.setReference("ITU-T T.38 Procedures for real-time Group 3 facsimile communicating over IP networks")
if mibBuilder.loadTexts:
    cxeCallCtrlT38LsRedundancy.setDescription("This object determines the extent of the Internet Fax Protocol (IFP) packet transmission redundancy for the low-speed control information exchanged during the first phase of a T.38 fax relay connection. Depending on whether Forward Error Correction (FEC) is enabled (cxeCallCtrlT38FecEnabled is set to 'true') or not, this object has different meanings. If FEC is disabled, then this object is the maximum number of prior IFP packets within a Unnumbered Datagram Protocol Transport Layer (UDPTL) packet carrying low speed information, not counting the primary or current IFP packet. If FEC is enabled, then this object is the maximum number of FEC messages within a UDPTL packet carrying low speed information. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'.")


class _CxeCallCtrlT38HsRedundancy_Type(Integer32):
    """Custom type cxeCallCtrlT38HsRedundancy based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2),
    )


_CxeCallCtrlT38HsRedundancy_Type.__name__ = "Integer32"
_CxeCallCtrlT38HsRedundancy_Object = MibTableColumn
cxeCallCtrlT38HsRedundancy = _CxeCallCtrlT38HsRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 16),
    _CxeCallCtrlT38HsRedundancy_Type()
)
cxeCallCtrlT38HsRedundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38HsRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38HsRedundancy.setReference("ITU-T T.38 Procedures for real-time Group 3 facsimile communicating over IP networks")
if mibBuilder.loadTexts:
    cxeCallCtrlT38HsRedundancy.setDescription("This object determines the extent of the Internet Fax Protocol (IFP) packet transmission redundancy for the high-speed control and image information exchanged following the initial low-speed phase of a T.38 fax relay connection. Depending on whether forward error correction (FEC) is enabled (cxeCallCtrlT38FecEnabled is set to 'true') or not. If FEC is disabled, then this object is the maximum number of prior IFP packets within a UDPTL packet carrying high speed information, not counting the primary or current IFP packet. If FEC is enabled, then this object is the maximum number of FEC messages within a UDPTL packet carrying high speed information. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'.")


class _CxeCallCtrlT38NsfCountryCode_Type(CountryCodeITU):
    """Custom type cxeCallCtrlT38NsfCountryCode based on CountryCodeITU"""
    defaultValue = 173


_CxeCallCtrlT38NsfCountryCode_Type.__name__ = "CountryCodeITU"
_CxeCallCtrlT38NsfCountryCode_Object = MibTableColumn
cxeCallCtrlT38NsfCountryCode = _CxeCallCtrlT38NsfCountryCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 17),
    _CxeCallCtrlT38NsfCountryCode_Type()
)
cxeCallCtrlT38NsfCountryCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NsfCountryCode.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NsfCountryCode.setDescription("This object specifies the country code for identifying the country where the media gateway with non-standard capabilities was manufactured. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'. ")


class _CxeCallCtrlT38NsfVendorCode_Type(CxeTerminalProviderCode):
    """Custom type cxeCallCtrlT38NsfVendorCode based on CxeTerminalProviderCode"""
    defaultHexValue = "0051"


_CxeCallCtrlT38NsfVendorCode_Type.__name__ = "CxeTerminalProviderCode"
_CxeCallCtrlT38NsfVendorCode_Object = MibTableColumn
cxeCallCtrlT38NsfVendorCode = _CxeCallCtrlT38NsfVendorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 18),
    _CxeCallCtrlT38NsfVendorCode_Type()
)
cxeCallCtrlT38NsfVendorCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NsfVendorCode.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlT38NsfVendorCode.setDescription("Per its definition (ITU T.35), the Vendor Code (also called the Terminal Provider Code) in the Non-Standard Facilities (NSF) code is a two-byte field identifying the manufacturer of the media gateway with non-standard capabilities. This object is not applicable if cxeCallCtrlT38Inhibited is set to 'true'. ")


class _CxeCallCtrlVselDselFselSupport_Type(TruthValue):
    """Custom type cxeCallCtrlVselDselFselSupport based on TruthValue"""
    defaultValue = 2


_CxeCallCtrlVselDselFselSupport_Type.__name__ = "TruthValue"
_CxeCallCtrlVselDselFselSupport_Object = MibTableColumn
cxeCallCtrlVselDselFselSupport = _CxeCallCtrlVselDselFselSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 19),
    _CxeCallCtrlVselDselFselSupport_Type()
)
cxeCallCtrlVselDselFselSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlVselDselFselSupport.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlVselDselFselSupport.setDescription("This object is used to enable or disable VSEL, DSEL and FSEL support. VSEL: Voice codec, packet length and packet times Selection DSEL: Data codec, packet length and packet times Selection FSEL: Fax codec, packet length and packet times Selection If cxeCallCtrlVselDselFselSupport is true, then the media gateway must indicate prefered codec, packet length and packet times for an ATM connection. ")


class _CxeCallCtrlDefaultBearTraffic_Type(Integer32):
    """Custom type cxeCallCtrlDefaultBearTraffic based on Integer32"""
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
        *(("ipPvcAal5", 1),
          ("atmPvcAal2", 2),
          ("atmSvcAal2", 3),
          ("atmSvcAal1", 4))
    )


_CxeCallCtrlDefaultBearTraffic_Type.__name__ = "Integer32"
_CxeCallCtrlDefaultBearTraffic_Object = MibTableColumn
cxeCallCtrlDefaultBearTraffic = _CxeCallCtrlDefaultBearTraffic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 20),
    _CxeCallCtrlDefaultBearTraffic_Type()
)
cxeCallCtrlDefaultBearTraffic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cxeCallCtrlDefaultBearTraffic.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlDefaultBearTraffic.setDescription("This object specifies the combination of the network type (IP/ATM), virtual circuit type (PVC/SVC) and ATM adaptation layer type (AAL1/AAL2/AAL5) for the connection used in transporting bearer traffic. ipPvcAal5 (1) - The bearer traffic is transported in IP network, through Permanent Virtual Circuit(PVC) over AAL5 adaptation layer. atmPvcAal2 (2) - The bearer traffic is transported in ATM network, through Permanent Virtual Circuit(PVC) over AAL2 adaptation layer. atmSvcAal2 (3) - The bearer traffic is transported in ATM network, through Switching Virtual Circuit(SVC) over AAL2 adaptation layer. atmSvcAal1 (4) - The bearer traffic is transported in ATM network, through Switching Virtual Circuit(SVC) over AAL1 adaptation layer. If the call agent specifies the bear traffic type in the MGCP (Media Gateway Control Protocol) local connection options (CRCX request), then configuration of this object will have no effect, else the value of this object will be used when sending CRCX response.")
_CxeCallCtrlLastFailedMgcAddrType_Type = InetAddressType
_CxeCallCtrlLastFailedMgcAddrType_Object = MibTableColumn
cxeCallCtrlLastFailedMgcAddrType = _CxeCallCtrlLastFailedMgcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 21),
    _CxeCallCtrlLastFailedMgcAddrType_Type()
)
cxeCallCtrlLastFailedMgcAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cxeCallCtrlLastFailedMgcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlLastFailedMgcAddrType.setDescription("This object indicates the address type, either IPv4 or IPv6, of cxeCallCtrlLastFailedMgcAddress. ")
_CxeCallCtrlLastFailedMgcAddress_Type = InetAddress
_CxeCallCtrlLastFailedMgcAddress_Object = MibTableColumn
cxeCallCtrlLastFailedMgcAddress = _CxeCallCtrlLastFailedMgcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 1, 1, 22),
    _CxeCallCtrlLastFailedMgcAddress_Type()
)
cxeCallCtrlLastFailedMgcAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cxeCallCtrlLastFailedMgcAddress.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlLastFailedMgcAddress.setDescription("This object indicates the address of MGC (Media Gateway Controller) with which the media gateway had tried to communicate lastly but failed.")
_CxeCallCtrlProfileTable_Object = MibTable
cxeCallCtrlProfileTable = _CxeCallCtrlProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cxeCallCtrlProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlProfileTable.setDescription("This table defines the call control profiles. A call control profile contains the call control information that a call agent uses to establish a call. In the call control profile, it has the following configurations: (1) The information of call agent, such as its address, connecting port, service type and version. (2) The maximum retry parameters in the message exchange between the call agent and the media gateway. (3) The timeout settings in the call control. A call control profile can be associated with a voice interface (DS0 group in TDM side), so all the calls set up in the voice interface will use the call control parameters from the profile. A call control profile can be associated with a Media Gateway Controller(MGC)/call agent redundant group (cMgcGrpParamTable defined in CISCO-MGC-MIB). In this case, the call agent information for the profile will be determined by the MGC redundant group. ")
_CxeCallCtrlProfileEntry_Object = MibTableRow
cxeCallCtrlProfileEntry = _CxeCallCtrlProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1)
)
cxeCallCtrlProfileEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-XGCP-EXT-MIB", "cxeCcProfileIndex"),
)
if mibBuilder.loadTexts:
    cxeCallCtrlProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlProfileEntry.setDescription("Each entry describes an instance of a call control profile in the media gateway. When an entry of call control profile is added to the table, the following object must be provided: cxeCcProfileName - an unique string of profile name to identify the profile. After the entry is added, all the accessible objects can be modified except cxeCcProfileName. If users want to modify the name of the call control profile, they have to delete the original entry and create another entry with the new name. ")
_CxeCcProfileIndex_Type = CCallControlProfileIndex
_CxeCcProfileIndex_Object = MibTableColumn
cxeCcProfileIndex = _CxeCcProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 1),
    _CxeCcProfileIndex_Type()
)
cxeCcProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cxeCcProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileIndex.setDescription("This object uniquely identifies the call control profile.")


class _CxeCcProfileName_Type(DisplayString):
    """Custom type cxeCcProfileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CxeCcProfileName_Type.__name__ = "DisplayString"
_CxeCcProfileName_Object = MibTableColumn
cxeCcProfileName = _CxeCcProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 2),
    _CxeCcProfileName_Type()
)
cxeCcProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileName.setDescription("A unique name for the profile. The name of the profile has to be unique among all entries of the table. This object is mandatory during the creation of the entry. This object can not be modified. If users want to modify the name of the call control profile, they have to delete the original entry and create another entry with the designated name. ")


class _CxeCcProfileNumVifs_Type(Integer32):
    """Custom type cxeCcProfileNumVifs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CxeCcProfileNumVifs_Type.__name__ = "Integer32"
_CxeCcProfileNumVifs_Object = MibTableColumn
cxeCcProfileNumVifs = _CxeCcProfileNumVifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 3),
    _CxeCcProfileNumVifs_Type()
)
cxeCcProfileNumVifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cxeCcProfileNumVifs.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileNumVifs.setDescription("This object reprsents the total number of voice interface (DS0 group) associated with this call control profile. The value of '0' means there is no voice interfaces associated with the profile. Before the call control profile can be deleted, this object should have the value of 0 (means all voice interfaces should be de-associated with the profile before the profile can be deleted). ")


class _CxeCcProfileMgcGrpNum_Type(Integer32):
    """Custom type cxeCcProfileMgcGrpNum based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CxeCcProfileMgcGrpNum_Type.__name__ = "Integer32"
_CxeCcProfileMgcGrpNum_Object = MibTableColumn
cxeCcProfileMgcGrpNum = _CxeCcProfileMgcGrpNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 4),
    _CxeCcProfileMgcGrpNum_Type()
)
cxeCcProfileMgcGrpNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileMgcGrpNum.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileMgcGrpNum.setDescription("This object indicates which MGC Redundant group number that the call control profile will be used. The value is the index to MGC Redundant Group Table (cMgcGrpParamTable). There are two conditions for associating a MGC group with a profile: 1. At least one MGC is associated with the MGC group 2. At least one protocol is associated with the MGC group After a MGC Redundant Group is associated with the profile (cxeCcProfileMgcGrpNum > 0): In the call setup, the parameters of MGCs within the MGC Redundant Group will be sequentially tried according to its preference. The value of '0' means there is no MGC Redundant Group associated with the profile. This object takes the precedence of object cxeCcProfileMgcAddress of the profile. If users try to set a value to cxeCcProfileMgcAddress while the value of this object is non-zero, the set will be rejected. Before the call control profile can be deleted, this object should have the value of 0. Which means MGC Redundant Group should be de-associated with the profile before the profile can be deleted.")


class _CxeCcProfileMgcAddrType_Type(InetAddressType):
    """Custom type cxeCcProfileMgcAddrType based on InetAddressType"""
    defaultValue = 1


_CxeCcProfileMgcAddrType_Type.__name__ = "InetAddressType"
_CxeCcProfileMgcAddrType_Object = MibTableColumn
cxeCcProfileMgcAddrType = _CxeCcProfileMgcAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 5),
    _CxeCcProfileMgcAddrType_Type()
)
cxeCcProfileMgcAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileMgcAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileMgcAddrType.setDescription("This object identifies the address type applicable to cxeCcProfileMgcAddress.")


class _CxeCcProfileMgcAddress_Type(InetAddress):
    """Custom type cxeCcProfileMgcAddress based on InetAddress"""
    defaultHexValue = "00000000"


_CxeCcProfileMgcAddress_Type.__name__ = "InetAddress"
_CxeCcProfileMgcAddress_Object = MibTableColumn
cxeCcProfileMgcAddress = _CxeCcProfileMgcAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 6),
    _CxeCcProfileMgcAddress_Type()
)
cxeCcProfileMgcAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileMgcAddress.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileMgcAddress.setDescription("This object specifies the address of Media Gateway Controller (MGC) configured in the profile. When cxeCcProfileMgcGrpNum is non-zero (which menas using MGC group), this object can not be set.")


class _CxeCcProfileProtocolIdx_Type(Integer32):
    """Custom type cxeCcProfileProtocolIdx based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CxeCcProfileProtocolIdx_Type.__name__ = "Integer32"
_CxeCcProfileProtocolIdx_Object = MibTableColumn
cxeCcProfileProtocolIdx = _CxeCcProfileProtocolIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 7),
    _CxeCcProfileProtocolIdx_Type()
)
cxeCcProfileProtocolIdx.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileProtocolIdx.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileProtocolIdx.setDescription("This object specifies the protocol that the media gateway should communicate with MGC during call setup. It is the index of the protocol table(cMediaGwProtocolTable). If cxeCcProfileMgcGrpNum is non-zero, the value of this object will be ignored. The protocol will be determined by the MGC group.")


class _CxeCcProfileXgcpRetryMethod_Type(CXgcpRetryMethod):
    """Custom type cxeCcProfileXgcpRetryMethod based on CXgcpRetryMethod"""
    defaultValue = 1


_CxeCcProfileXgcpRetryMethod_Type.__name__ = "CXgcpRetryMethod"
_CxeCcProfileXgcpRetryMethod_Object = MibTableColumn
cxeCcProfileXgcpRetryMethod = _CxeCcProfileXgcpRetryMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 8),
    _CxeCcProfileXgcpRetryMethod_Type()
)
cxeCcProfileXgcpRetryMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileXgcpRetryMethod.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileXgcpRetryMethod.setDescription("This object specifies the command/response retry method when the media gateway communicates with the MGC in xGCP protocols.")


class _CxeCcProfileRetryMax1_Type(Integer32):
    """Custom type cxeCcProfileRetryMax1 based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CxeCcProfileRetryMax1_Type.__name__ = "Integer32"
_CxeCcProfileRetryMax1_Object = MibTableColumn
cxeCcProfileRetryMax1 = _CxeCcProfileRetryMax1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 9),
    _CxeCcProfileRetryMax1_Type()
)
cxeCcProfileRetryMax1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax1.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax1.setReference("Refer to PKT-SP-EC-MGCP-I04-011221 specification Section 3.4.2")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax1.setDescription("This object contains the suspicious error threshold for signaling messages.")


class _CxeCcProfileDnsLookupMax1_Type(TruthValue):
    """Custom type cxeCcProfileDnsLookupMax1 based on TruthValue"""
    defaultValue = 1


_CxeCcProfileDnsLookupMax1_Type.__name__ = "TruthValue"
_CxeCcProfileDnsLookupMax1_Object = MibTableColumn
cxeCcProfileDnsLookupMax1 = _CxeCcProfileDnsLookupMax1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 10),
    _CxeCcProfileDnsLookupMax1_Type()
)
cxeCcProfileDnsLookupMax1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileDnsLookupMax1.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileDnsLookupMax1.setDescription("This object enables/disables the Max1 Domain Name Server (DNS) query operation when Max1 expires. This object is used when a gateway-initiated message is not acknowledged by the MGC. If the object is 'true', a DNS query is performed to re-resolve MGC's domain name after exhausting Max1 retries on any IP address associated with the MGC.")


class _CxeCcProfileRetryMax2_Type(Integer32):
    """Custom type cxeCcProfileRetryMax2 based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CxeCcProfileRetryMax2_Type.__name__ = "Integer32"
_CxeCcProfileRetryMax2_Object = MibTableColumn
cxeCcProfileRetryMax2 = _CxeCcProfileRetryMax2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 11),
    _CxeCcProfileRetryMax2_Type()
)
cxeCcProfileRetryMax2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax2.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax2.setReference("Refer to PKT-SP-EC-MGCP-I04-011221 specification Section 3.4.2")
if mibBuilder.loadTexts:
    cxeCcProfileRetryMax2.setDescription("This object contains the disconnect error threshold for signaling messages.")


class _CxeCcProfileDnsLookupMax2_Type(TruthValue):
    """Custom type cxeCcProfileDnsLookupMax2 based on TruthValue"""
    defaultValue = 1


_CxeCcProfileDnsLookupMax2_Type.__name__ = "TruthValue"
_CxeCcProfileDnsLookupMax2_Object = MibTableColumn
cxeCcProfileDnsLookupMax2 = _CxeCcProfileDnsLookupMax2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 12),
    _CxeCcProfileDnsLookupMax2_Type()
)
cxeCcProfileDnsLookupMax2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileDnsLookupMax2.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileDnsLookupMax2.setDescription("This object enables/disables the Max2 Domain Name Server (DNS) query operation when Max2 expires. This object is used when a gateway-initiated message is not acknowledged by the MGC. If the object is 'true', a DNS query is performed to re-resolve MGC's domain name after exhausting Max2 retries on the last IP address associated with the MGC.")


class _CxeCcProfileMwiTimeout_Type(Integer32):
    """Custom type cxeCcProfileMwiTimeout based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CxeCcProfileMwiTimeout_Type.__name__ = "Integer32"
_CxeCcProfileMwiTimeout_Object = MibTableColumn
cxeCcProfileMwiTimeout = _CxeCcProfileMwiTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 13),
    _CxeCcProfileMwiTimeout_Type()
)
cxeCcProfileMwiTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileMwiTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileMwiTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cxeCcProfileMwiTimeout.setReference("GR-506-CORE, section 17.2.3")
if mibBuilder.loadTexts:
    cxeCcProfileMwiTimeout.setDescription("The timeout value for the message waiting indicator tone. Message Waiting Indicator (MWI) tone is used with message waiting services, it indicates that the media gateway is ready to accept address information or other information from an access line.")


class _CxeCcProfileTsmaxTimeout_Type(Integer32):
    """Custom type cxeCcProfileTsmaxTimeout based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CxeCcProfileTsmaxTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTsmaxTimeout_Object = MibTableColumn
cxeCcProfileTsmaxTimeout = _CxeCcProfileTsmaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 14),
    _CxeCcProfileTsmaxTimeout_Type()
)
cxeCcProfileTsmaxTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTsmaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTsmaxTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTsmaxTimeout.setDescription("The timeout value for retransmission removal. The gateway uses the value of this object to determine how long for the MGCP messages stored in the retransmission queue before they are discarded.")


class _CxeCcProfileTdinitTimeout_Type(Integer32):
    """Custom type cxeCcProfileTdinitTimeout based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CxeCcProfileTdinitTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTdinitTimeout_Object = MibTableColumn
cxeCcProfileTdinitTimeout = _CxeCcProfileTdinitTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 15),
    _CxeCcProfileTdinitTimeout_Type()
)
cxeCcProfileTdinitTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTdinitTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTdinitTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTdinitTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileTdinitTimeout.setDescription("The voice interface (DS0 group) becomes disconnected when the media gateway tries to communicate with the call agent and the retransmission procedure times out after retrying. The voice interface (DS0 group) in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the expiration of the timer, or the reception of call agent command or the detection of local user activity for the voice interface (DS0 group). When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the media gateway sends the Restart In Progress command with the restart method as RM:disconnected to the call agent.")


class _CxeCcProfileTdminTimeout_Type(Integer32):
    """Custom type cxeCcProfileTdminTimeout based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CxeCcProfileTdminTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTdminTimeout_Object = MibTableColumn
cxeCcProfileTdminTimeout = _CxeCcProfileTdminTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 17),
    _CxeCcProfileTdminTimeout_Type()
)
cxeCcProfileTdminTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTdminTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTdminTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTdminTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileTdminTimeout.setDescription("The DS0 group (voice interface) becomes disconnected when it tries to communicate with the call agent and the retransmission procedure times out after retrying. The DS0 group (voice interface ) in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the end of this timer, or the reception of call agent command or the detection of local user activity for the DS0 group(voice interface). When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the Voice Gateway sends the Restart In Progress command with the restart method as RM:disconnected to the call agent. In case of local user activity, a provisionable disconnected minimum waiting delay (Tdmin) must have been elapsed since the gateway became disconnected. The minimum waiting delay (Tdmin) timeout value used by the voice Gateway to send the Restart In Progress with the restart method as RM:disconnected to the call agent if there is any local user activity is defined by this object. Media gateway initiated delete connection (DLCX) or restart in progress (RSIP) commands are not considered as local user activity. The events observed on the TDM interface or on the network constitute the local user activity.")


class _CxeCcProfileTdmaxTimeout_Type(Integer32):
    """Custom type cxeCcProfileTdmaxTimeout based on Integer32"""
    defaultValue = 600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CxeCcProfileTdmaxTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTdmaxTimeout_Object = MibTableColumn
cxeCcProfileTdmaxTimeout = _CxeCcProfileTdmaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 18),
    _CxeCcProfileTdmaxTimeout_Type()
)
cxeCcProfileTdmaxTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTdmaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTdmaxTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTdmaxTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileTdmaxTimeout.setDescription("The maximum waiting delay (Tdmax) timeout value used by the media gateway to send the Restart In Progress with the restart method as RM:disconnected to the call agent when the voice interface associated ds0-group disconnection condition occurs. The DS0 group (voice interface) becomes disconnected when it tries to communicate with the call agent and the retransmission procedure times out after retrying. The DS0 group (voice interface) in disconnected state starts the disconnected timer initialised to the random value and uniformly distributed between 1 and initial waiting delay (Tdinit) in seconds. The gateway waits for either the expiration of the timer, or the reception of call agent command or the detection of local user activity for the DS0 group (voice interface). When the disconnected timer elapses, or when a command is received from the call agent or when there is a local user activity, the media gateway sends the Restart In Progress command with the restart method as RM:disconnected to the call agent. If the disconnected procedure still left the DS0 group (voice interface) disconnected, the disconnected timer is doubled subject to a provisionable disconnected maximum waiting delay (Tdmax) in seconds and the gateway starts the new disconnected procedure again. Once the maximum value is reached, the subsequent disconnected Restart In Progress commands use the maximum waiting delay (Tdmax).")


class _CxeCcProfileTcritTimeout_Type(Integer32):
    """Custom type cxeCcProfileTcritTimeout based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CxeCcProfileTcritTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTcritTimeout_Object = MibTableColumn
cxeCcProfileTcritTimeout = _CxeCcProfileTcritTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 19),
    _CxeCcProfileTcritTimeout_Type()
)
cxeCcProfileTcritTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTcritTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTcritTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTcritTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileTcritTimeout.setDescription("This object represents the timeout value for the critical timer. If used along with a digit map, the timer is started when the last digit is received. i.e and when no more digits are required for a digit map match. After this timer expires, the digit map match is assumed to be complete. If used without a digit map, the timer is started immediately and cancelled (but not restarted) as soon as a digit is entered. This object is used by call processing when it processes mid-call DTMF digit reporting.")


class _CxeCcProfileTparTimeout_Type(Integer32):
    """Custom type cxeCcProfileTparTimeout based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CxeCcProfileTparTimeout_Type.__name__ = "Integer32"
_CxeCcProfileTparTimeout_Object = MibTableColumn
cxeCcProfileTparTimeout = _CxeCcProfileTparTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 20),
    _CxeCcProfileTparTimeout_Type()
)
cxeCcProfileTparTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileTparTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileTparTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileTparTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileTparTimeout.setDescription(" This object represents the partial dial timeout and is used along with a digit map as the inter-digit timer. This object is used by call processing when it processes mid-call DTMF digit reporting. The timer is not started until the first digit is entered, and the timer is restarted after each new digit is entered untill either a digit map match or mismatch occurs. ")


class _CxeCcProfileThistTimeout_Type(Integer32):
    """Custom type cxeCcProfileThistTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CxeCcProfileThistTimeout_Type.__name__ = "Integer32"
_CxeCcProfileThistTimeout_Object = MibTableColumn
cxeCcProfileThistTimeout = _CxeCcProfileThistTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 21),
    _CxeCcProfileThistTimeout_Type()
)
cxeCcProfileThistTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileThistTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileThistTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileThistTimeout.setReference("RFC2705, Section 4.4.7 ")
if mibBuilder.loadTexts:
    cxeCcProfileThistTimeout.setDescription("The MGCP protocol is organized as set of transactions, each of which is composed of a command and a resonse. The MGCP messages, being carried over UDP, may be subject to losses. In the absence of a timely response, commands are repeated. The media gateway must keep in memory a list of the responses that it sent to recent transactions, and a list of the transactions that are currently being executed. Recent is here defined by the value of cxeCcProfileThistTimeout that specifies the number of seconds that responses to old transactions must be kept for. ")


class _CxeCcProfileRtTimeout_Type(Integer32):
    """Custom type cxeCcProfileRtTimeout based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileRtTimeout_Type.__name__ = "Integer32"
_CxeCcProfileRtTimeout_Object = MibTableColumn
cxeCcProfileRtTimeout = _CxeCcProfileRtTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 22),
    _CxeCcProfileRtTimeout_Type()
)
cxeCcProfileRtTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRtTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRtTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileRtTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileRtTimeout.setDescription("This object specifies time for which the local ring back tone (towards the TDM) will be generated unless interrupted (e.g., by the answer from the called party or a delete connection command from the Call Agent). The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileRbkTimeout_Type(Integer32):
    """Custom type cxeCcProfileRbkTimeout based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileRbkTimeout_Type.__name__ = "Integer32"
_CxeCcProfileRbkTimeout_Object = MibTableColumn
cxeCcProfileRbkTimeout = _CxeCcProfileRbkTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 23),
    _CxeCcProfileRbkTimeout_Type()
)
cxeCcProfileRbkTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRbkTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRbkTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileRbkTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileRbkTimeout.setDescription("This object specifies time for which the remote ring back tone (towards the packet network) will be generated unless interrupted (e.g., by the answer from the called party or a delete connection command from the Call Agent). The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileCgTimeout_Type(Integer32):
    """Custom type cxeCcProfileCgTimeout based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileCgTimeout_Type.__name__ = "Integer32"
_CxeCcProfileCgTimeout_Object = MibTableColumn
cxeCcProfileCgTimeout = _CxeCcProfileCgTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 24),
    _CxeCcProfileCgTimeout_Type()
)
cxeCcProfileCgTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileCgTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileCgTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileCgTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileCgTimeout.setDescription("This object specifies time for network congestion tone will be generated. The network congestion tone will be generated when the network resources or bandwidth exceed their threholds. The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileBzTimeout_Type(Integer32):
    """Custom type cxeCcProfileBzTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileBzTimeout_Type.__name__ = "Integer32"
_CxeCcProfileBzTimeout_Object = MibTableColumn
cxeCcProfileBzTimeout = _CxeCcProfileBzTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 25),
    _CxeCcProfileBzTimeout_Type()
)
cxeCcProfileBzTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileBzTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileBzTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileBzTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileBzTimeout.setDescription("This object specifies time for which the busy tone will be generated unless interrupted (e.g., by the hangup from the calling party). The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileDlTimeout_Type(Integer32):
    """Custom type cxeCcProfileDlTimeout based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileDlTimeout_Type.__name__ = "Integer32"
_CxeCcProfileDlTimeout_Object = MibTableColumn
cxeCcProfileDlTimeout = _CxeCcProfileDlTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 26),
    _CxeCcProfileDlTimeout_Type()
)
cxeCcProfileDlTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileDlTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileDlTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileDlTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileDlTimeout.setDescription("This object specifies time for which the dial tone will be generated unless interrupted (e.g., by the first DTMF digit from the calling party). The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileSlTimeout_Type(Integer32):
    """Custom type cxeCcProfileSlTimeout based on Integer32"""
    defaultValue = 16

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileSlTimeout_Type.__name__ = "Integer32"
_CxeCcProfileSlTimeout_Object = MibTableColumn
cxeCcProfileSlTimeout = _CxeCcProfileSlTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 27),
    _CxeCcProfileSlTimeout_Type()
)
cxeCcProfileSlTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileSlTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileSlTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileSlTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileSlTimeout.setDescription("This object specifies time for which the stutter dial tone or confirmation dial tone will be generated unless interrupted (e.g., by the first DTMF digit from the calling party). The value of '0' indicates that the tone will be generated indefinitely unless interrupted. ")


class _CxeCcProfileRgTimeout_Type(Integer32):
    """Custom type cxeCcProfileRgTimeout based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileRgTimeout_Type.__name__ = "Integer32"
_CxeCcProfileRgTimeout_Object = MibTableColumn
cxeCcProfileRgTimeout = _CxeCcProfileRgTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 28),
    _CxeCcProfileRgTimeout_Type()
)
cxeCcProfileRgTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRgTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRgTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileRgTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileRgTimeout.setDescription("This object specifies time for which the ringing cadence will be generated towards the basic PBX unless interrupted (e.g., by the answer from the called party or a delete connection command from the Call Agent). This is also the time for which remote inband ring back tone will be played towards the packet network. The value of '0' indicates that the cadence will be generated indefinitely unless interrupted. ")


class _CxeCcProfileRoTimeout_Type(Integer32):
    """Custom type cxeCcProfileRoTimeout based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CxeCcProfileRoTimeout_Type.__name__ = "Integer32"
_CxeCcProfileRoTimeout_Object = MibTableColumn
cxeCcProfileRoTimeout = _CxeCcProfileRoTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 29),
    _CxeCcProfileRoTimeout_Type()
)
cxeCcProfileRoTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRoTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRoTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileRoTimeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileRoTimeout.setDescription("This object specifies time for which the reorder tone or fast busy tone will be generated unless interrupted (e.g., by the hangup from the called party). The value of '0' indicates that the cadence will be generated indefinitely unless interrupted. ")


class _CxeCcProfileCot1Timeout_Type(Integer32):
    """Custom type cxeCcProfileCot1Timeout based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CxeCcProfileCot1Timeout_Type.__name__ = "Integer32"
_CxeCcProfileCot1Timeout_Object = MibTableColumn
cxeCcProfileCot1Timeout = _CxeCcProfileCot1Timeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 30),
    _CxeCcProfileCot1Timeout_Type()
)
cxeCcProfileCot1Timeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileCot1Timeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileCot1Timeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileCot1Timeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileCot1Timeout.setDescription("This object specifies time for which the continuity test tone 1 will be generated unless interrupted. The value of '0' indicates that the cadence will be generated indefinitely unless interrupted. ")


class _CxeCcProfileCot2Timeout_Type(Integer32):
    """Custom type cxeCcProfileCot2Timeout based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CxeCcProfileCot2Timeout_Type.__name__ = "Integer32"
_CxeCcProfileCot2Timeout_Object = MibTableColumn
cxeCcProfileCot2Timeout = _CxeCcProfileCot2Timeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 31),
    _CxeCcProfileCot2Timeout_Type()
)
cxeCcProfileCot2Timeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileCot2Timeout.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileCot2Timeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cxeCcProfileCot2Timeout.setReference("RFC2705, Section 6 Event Packages")
if mibBuilder.loadTexts:
    cxeCcProfileCot2Timeout.setDescription("This object specifies time for which the continuity test tone 2 will be generated unless interrupted. The value of '0' indicates that the cadence will be generated indefinitely unless interrupted. ")
_CxeCcProfileRowStatus_Type = RowStatus
_CxeCcProfileRowStatus_Object = MibTableColumn
cxeCcProfileRowStatus = _CxeCcProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 1, 1, 2, 1, 32),
    _CxeCcProfileRowStatus_Type()
)
cxeCcProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cxeCcProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileRowStatus.setDescription("This object is used by users for adding/deleting an entry from the table. The entry can't be deleted if the value of cxeCcProfileNumVifs is greater than zero or the value of cxeCcProfileMgcGrpNum is greater than zero.")
_CxeCallCtrlMIBConformance_ObjectIdentity = ObjectIdentity
cxeCallCtrlMIBConformance = _CxeCallCtrlMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2)
)
_CxeCallCtrlMIBCompliances_ObjectIdentity = ObjectIdentity
cxeCallCtrlMIBCompliances = _CxeCallCtrlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2, 1)
)
_CxeCallCtrlMIBGroups_ObjectIdentity = ObjectIdentity
cxeCallCtrlMIBGroups = _CxeCallCtrlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2, 2)
)

# Managed Objects groups

cxeCallCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2, 2, 1)
)
cxeCallCtrlGroup.setObjects(
      *(("CISCO-XGCP-EXT-MIB", "cxeCallCtrlControlServiceType"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlBearerServiceType"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlVoIpDtmfRelayMode"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlVoIpDtmfCodec"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlVoAal2DtmfRelayMode"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlVoAal2DtmfCodec"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlTsePayload"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlNetNseTimer"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlRtcpRcvTimer"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlIgnoreAal2LcoCodec"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlDigitMapOrder"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38Inhibited"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38NseRspTimer"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38FecEnabled"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38LsRedundancy"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38HsRedundancy"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38NsfCountryCode"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlT38NsfVendorCode"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlVselDselFselSupport"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlDefaultBearTraffic"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlLastFailedMgcAddrType"),
        ("CISCO-XGCP-EXT-MIB", "cxeCallCtrlLastFailedMgcAddress"))
)
if mibBuilder.loadTexts:
    cxeCallCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cxeCallCtrlGroup.setDescription("This group contains objects that apply to the call control general configuration in a media gateway. ")

cxeCcProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2, 2, 2)
)
cxeCcProfileGroup.setObjects(
      *(("CISCO-XGCP-EXT-MIB", "cxeCcProfileName"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileNumVifs"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileMgcGrpNum"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileMgcAddrType"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileMgcAddress"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileProtocolIdx"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileXgcpRetryMethod"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRetryMax1"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileDnsLookupMax1"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRetryMax2"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileDnsLookupMax2"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileMwiTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTsmaxTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTdinitTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTdminTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTdmaxTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTcritTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileTparTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileThistTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRtTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRbkTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileCgTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileBzTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileDlTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileSlTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRgTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRoTimeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileCot1Timeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileCot2Timeout"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cxeCcProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cxeCcProfileGroup.setDescription("This group contains objects that apply to the call control profile configuration in a media gateway. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cxeCallCtrlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 325, 2, 1, 1)
)
cxeCallCtrlMIBCompliance.setObjects(
      *(("CISCO-XGCP-EXT-MIB", "cxeCallCtrlGroup"),
        ("CISCO-XGCP-EXT-MIB", "cxeCcProfileGroup"))
)
if mibBuilder.loadTexts:
    cxeCallCtrlMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cxeCallCtrlMIBCompliance.setDescription("The compliance statement for the SNMP entities which implement ciscoXgcpExtMIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-XGCP-EXT-MIB",
    **{"DtmfRelayMode": DtmfRelayMode,
       "DtmfCodecType": DtmfCodecType,
       "CxeTerminalProviderCode": CxeTerminalProviderCode,
       "ciscoXgcpExtMIB": ciscoXgcpExtMIB,
       "cxgcpExtObjects": cxgcpExtObjects,
       "cxgcpExtConfig": cxgcpExtConfig,
       "cxeCallCtrlConfigTable": cxeCallCtrlConfigTable,
       "cxeCallCtrlConfigEntry": cxeCallCtrlConfigEntry,
       "cxeCallCtrlControlServiceType": cxeCallCtrlControlServiceType,
       "cxeCallCtrlBearerServiceType": cxeCallCtrlBearerServiceType,
       "cxeCallCtrlVoIpDtmfRelayMode": cxeCallCtrlVoIpDtmfRelayMode,
       "cxeCallCtrlVoIpDtmfCodec": cxeCallCtrlVoIpDtmfCodec,
       "cxeCallCtrlVoAal2DtmfRelayMode": cxeCallCtrlVoAal2DtmfRelayMode,
       "cxeCallCtrlVoAal2DtmfCodec": cxeCallCtrlVoAal2DtmfCodec,
       "cxeCallCtrlTsePayload": cxeCallCtrlTsePayload,
       "cxeCallCtrlNetNseTimer": cxeCallCtrlNetNseTimer,
       "cxeCallCtrlRtcpRcvTimer": cxeCallCtrlRtcpRcvTimer,
       "cxeCallCtrlIgnoreAal2LcoCodec": cxeCallCtrlIgnoreAal2LcoCodec,
       "cxeCallCtrlDigitMapOrder": cxeCallCtrlDigitMapOrder,
       "cxeCallCtrlT38Inhibited": cxeCallCtrlT38Inhibited,
       "cxeCallCtrlT38NseRspTimer": cxeCallCtrlT38NseRspTimer,
       "cxeCallCtrlT38FecEnabled": cxeCallCtrlT38FecEnabled,
       "cxeCallCtrlT38LsRedundancy": cxeCallCtrlT38LsRedundancy,
       "cxeCallCtrlT38HsRedundancy": cxeCallCtrlT38HsRedundancy,
       "cxeCallCtrlT38NsfCountryCode": cxeCallCtrlT38NsfCountryCode,
       "cxeCallCtrlT38NsfVendorCode": cxeCallCtrlT38NsfVendorCode,
       "cxeCallCtrlVselDselFselSupport": cxeCallCtrlVselDselFselSupport,
       "cxeCallCtrlDefaultBearTraffic": cxeCallCtrlDefaultBearTraffic,
       "cxeCallCtrlLastFailedMgcAddrType": cxeCallCtrlLastFailedMgcAddrType,
       "cxeCallCtrlLastFailedMgcAddress": cxeCallCtrlLastFailedMgcAddress,
       "cxeCallCtrlProfileTable": cxeCallCtrlProfileTable,
       "cxeCallCtrlProfileEntry": cxeCallCtrlProfileEntry,
       "cxeCcProfileIndex": cxeCcProfileIndex,
       "cxeCcProfileName": cxeCcProfileName,
       "cxeCcProfileNumVifs": cxeCcProfileNumVifs,
       "cxeCcProfileMgcGrpNum": cxeCcProfileMgcGrpNum,
       "cxeCcProfileMgcAddrType": cxeCcProfileMgcAddrType,
       "cxeCcProfileMgcAddress": cxeCcProfileMgcAddress,
       "cxeCcProfileProtocolIdx": cxeCcProfileProtocolIdx,
       "cxeCcProfileXgcpRetryMethod": cxeCcProfileXgcpRetryMethod,
       "cxeCcProfileRetryMax1": cxeCcProfileRetryMax1,
       "cxeCcProfileDnsLookupMax1": cxeCcProfileDnsLookupMax1,
       "cxeCcProfileRetryMax2": cxeCcProfileRetryMax2,
       "cxeCcProfileDnsLookupMax2": cxeCcProfileDnsLookupMax2,
       "cxeCcProfileMwiTimeout": cxeCcProfileMwiTimeout,
       "cxeCcProfileTsmaxTimeout": cxeCcProfileTsmaxTimeout,
       "cxeCcProfileTdinitTimeout": cxeCcProfileTdinitTimeout,
       "cxeCcProfileTdminTimeout": cxeCcProfileTdminTimeout,
       "cxeCcProfileTdmaxTimeout": cxeCcProfileTdmaxTimeout,
       "cxeCcProfileTcritTimeout": cxeCcProfileTcritTimeout,
       "cxeCcProfileTparTimeout": cxeCcProfileTparTimeout,
       "cxeCcProfileThistTimeout": cxeCcProfileThistTimeout,
       "cxeCcProfileRtTimeout": cxeCcProfileRtTimeout,
       "cxeCcProfileRbkTimeout": cxeCcProfileRbkTimeout,
       "cxeCcProfileCgTimeout": cxeCcProfileCgTimeout,
       "cxeCcProfileBzTimeout": cxeCcProfileBzTimeout,
       "cxeCcProfileDlTimeout": cxeCcProfileDlTimeout,
       "cxeCcProfileSlTimeout": cxeCcProfileSlTimeout,
       "cxeCcProfileRgTimeout": cxeCcProfileRgTimeout,
       "cxeCcProfileRoTimeout": cxeCcProfileRoTimeout,
       "cxeCcProfileCot1Timeout": cxeCcProfileCot1Timeout,
       "cxeCcProfileCot2Timeout": cxeCcProfileCot2Timeout,
       "cxeCcProfileRowStatus": cxeCcProfileRowStatus,
       "cxeCallCtrlMIBConformance": cxeCallCtrlMIBConformance,
       "cxeCallCtrlMIBCompliances": cxeCallCtrlMIBCompliances,
       "cxeCallCtrlMIBCompliance": cxeCallCtrlMIBCompliance,
       "cxeCallCtrlMIBGroups": cxeCallCtrlMIBGroups,
       "cxeCallCtrlGroup": cxeCallCtrlGroup,
       "cxeCcProfileGroup": cxeCcProfileGroup}
)
