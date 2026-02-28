# SNMP MIB module (CISCO-WAN-RTP-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-RTP-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:30 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoWanRtpConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20)
)
if mibBuilder.loadTexts:
    ciscoWanRtpConnMIB.setRevisions(
        ("2005-04-12 00:00",
         "2003-10-20 00:00",
         "2003-05-23 00:00",
         "2002-05-20 00:00",
         "2001-11-28 00:00",
         "2001-03-15 15:00")
    )
if mibBuilder.loadTexts:
    ciscoWanRtpConnMIB.setLastUpdated("200504120000Z")
if mibBuilder.loadTexts:
    ciscoWanRtpConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanRtpConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vism@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanRtpConnMIB.setDescription("The MIB module is defined for establishing connection between an endpoint and another endpoint on a remote VISM in the case of VoIP(Voice over IP) trunking application.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanRtpConnMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanRtpConnMIBObjects = _CiscoWanRtpConnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1)
)
_VismRtpConnGrp_ObjectIdentity = ObjectIdentity
vismRtpConnGrp = _VismRtpConnGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1)
)
_VismRtpConnGrpTable_Object = MibTable
vismRtpConnGrpTable = _VismRtpConnGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1)
)
if mibBuilder.loadTexts:
    vismRtpConnGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnGrpTable.setDescription("This table defines attributes used to set up a static trunked VoIP connection between an endpoint and another endpoint on a remote VISM. The maximum number of RTP connections that can be established is based on the current codec template, which is vismAppliedTemplate(defined in CISCO-VISM-MODULE-MIB MIB) object. Before establishing the connection, endpoints on either VISM's should have been created and the line signaling type needs to be configured. ")
_VismRtpConnGrpEntry_Object = MibTableRow
vismRtpConnGrpEntry = _VismRtpConnGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1)
)
vismRtpConnGrpEntry.setIndexNames(
    (0, "CISCO-WAN-RTP-CONN-MIB", "vismRtpConnNum"),
)
if mibBuilder.loadTexts:
    vismRtpConnGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnGrpEntry.setDescription("An entry in the vismRtpConnGrpTable. This table applies to VoIP trunking applications. The configuration is retained after VISM card reboots. vismRtpCodecType, vismRtpPktPeriod, vismRtpBearerTos, vismRtpConnMode, vismRtpVad, vismRtpVadTimer, vismRtpDtmfTransport, vismRtpCasTransport, vismRtpTriRedundancy, and vismRtpICSEnable can be modified after a connection is established. The rest cannot be modified after a connection is created. ")


class _VismRtpConnNum_Type(Integer32):
    """Custom type vismRtpConnNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismRtpConnNum_Type.__name__ = "Integer32"
_VismRtpConnNum_Object = MibTableColumn
vismRtpConnNum = _VismRtpConnNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 1),
    _VismRtpConnNum_Type()
)
vismRtpConnNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vismRtpConnNum.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnNum.setDescription(" This is the connection number in vismRtpConnGrpTable. ")


class _VismRtpEndptNum_Type(Integer32):
    """Custom type vismRtpEndptNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_VismRtpEndptNum_Type.__name__ = "Integer32"
_VismRtpEndptNum_Object = MibTableColumn
vismRtpEndptNum = _VismRtpEndptNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 2),
    _VismRtpEndptNum_Type()
)
vismRtpEndptNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpEndptNum.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpEndptNum.setDescription("This object defines the endpoint number to which the RTP connection associated. It is the same as mgEndpointNumber object in mgEndpointTable(defined in CISCO-WAN-MG-MIB MIB). ")


class _VismRtpLocPort_Type(Integer32):
    """Custom type vismRtpLocPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(49648, 50142),
    )


_VismRtpLocPort_Type.__name__ = "Integer32"
_VismRtpLocPort_Object = MibTableColumn
vismRtpLocPort = _VismRtpLocPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 3),
    _VismRtpLocPort_Type()
)
vismRtpLocPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpLocPort.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpLocPort.setDescription("This object determines the static local RTP port (UDP) that this connection is using. Only even numbers are allowed as odd numbers are used for RTCP(Real-time transport control protocol) port. The local RTP port has to be unique as only one connection is allowed per port. ")
_VismRtpRmtIp_Type = IpAddress
_VismRtpRmtIp_Object = MibTableColumn
vismRtpRmtIp = _VismRtpRmtIp_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 4),
    _VismRtpRmtIp_Type()
)
vismRtpRmtIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpRmtIp.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpRmtIp.setDescription("This object determines the remote VISM's IP address. For every RTP connection the remote port and remote IP pair needs to be unique. ")


class _VismRtpRmtPort_Type(Integer32):
    """Custom type vismRtpRmtPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16384, 50142),
    )


_VismRtpRmtPort_Type.__name__ = "Integer32"
_VismRtpRmtPort_Object = MibTableColumn
vismRtpRmtPort = _VismRtpRmtPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 5),
    _VismRtpRmtPort_Type()
)
vismRtpRmtPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpRmtPort.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpRmtPort.setDescription("This object determines the static remote RTP port (UDP) that this connection is using. Only even numbers are allowed as odd numbers are used for RTCP port. The combination of remote ip and remote port needs to be unique for a connection. ")


class _VismRtpConnMode_Type(Integer32):
    """Custom type vismRtpConnMode based on Integer32"""
    defaultValue = 3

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
        *(("sendOnly", 1),
          ("rcvOnly", 2),
          ("sendAndRcv", 3),
          ("inactive", 4))
    )


_VismRtpConnMode_Type.__name__ = "Integer32"
_VismRtpConnMode_Object = MibTableColumn
vismRtpConnMode = _VismRtpConnMode_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 6),
    _VismRtpConnMode_Type()
)
vismRtpConnMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpConnMode.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnMode.setDescription("This object defines the packet transfer mode on the connection. 'sendOnly' - indicate send packet only. 'rcvOnly' - indicate receive packet only. 'sendAndRcv' - indicate send and receive packet. 'inactive' - indicate it cannot send nor receive any packet. ")


class _VismRtpBearerTos_Type(Integer32):
    """Custom type vismRtpBearerTos based on Integer32"""
    defaultValue = 160

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismRtpBearerTos_Type.__name__ = "Integer32"
_VismRtpBearerTos_Object = MibTableColumn
vismRtpBearerTos = _VismRtpBearerTos_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 7),
    _VismRtpBearerTos_Type()
)
vismRtpBearerTos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpBearerTos.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpBearerTos.setDescription("This object is used to provision the bitmask used for the Type Of Service (TOS) octet for cells carrying VoIP bearer (RTP) traffic. The first 3 bits denotes the precedence while the other bits denotes the TOS. Default value 160 = 0xA0 => Precedence = 5 and TOS nibble = 0. The bitmask can be only a byte value. ")


class _VismRtpCodecType_Type(Integer32):
    """Custom type vismRtpCodecType based on Integer32"""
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
              11,
              12,
              13,
              14,
              15)
        )
    )
    namedValues = NamedValues(
        *(("g711u", 1),
          ("g711a", 2),
          ("g726r32000", 3),
          ("g729a", 4),
          ("g729ab", 5),
          ("clearChannel", 6),
          ("g726r16000", 7),
          ("g726r24000", 8),
          ("g726r40000", 9),
          ("g723h", 11),
          ("g723ah", 12),
          ("g723l", 13),
          ("g723al", 14),
          ("lossless", 15))
    )


_VismRtpCodecType_Type.__name__ = "Integer32"
_VismRtpCodecType_Object = MibTableColumn
vismRtpCodecType = _VismRtpCodecType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 8),
    _VismRtpCodecType_Type()
)
vismRtpCodecType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpCodecType.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpCodecType.setDescription("This object is used to define what codec is used to transport voice packets on a RTP connection. 1 represents G.711u 2 represents G.711a 3 represents G.726 at rate 32 kbps 4 represents G.729a 5 represents G.729ab 6 represents clear channel 7 represents G.726 at rate 16 kbps 8 represents G.726 at rate 24 kbps 9 represents G.726 at rate 40 kbps 10 NOT USED 11 represents G.723.1-H 12 represents G.723.1a-H 13 represents G.723.1-L 14 represents G.723.1a-L 15 represents Lossless ")


class _VismRtpPktPeriod_Type(Integer32):
    """Custom type vismRtpPktPeriod based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(10,
              20,
              30,
              40,
              60)
        )
    )
    namedValues = NamedValues(
        *(("tenms", 10),
          ("twentyms", 20),
          ("thirtyms", 30),
          ("fourtyms", 40),
          ("sixtyms", 60))
    )


_VismRtpPktPeriod_Type.__name__ = "Integer32"
_VismRtpPktPeriod_Object = MibTableColumn
vismRtpPktPeriod = _VismRtpPktPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 9),
    _VismRtpPktPeriod_Type()
)
vismRtpPktPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpPktPeriod.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpPktPeriod.setDescription("This object gives the packetization period for a particular codec in milli secs. for G.711a allowed values are 10 & 20 for G.711u allowed values are 10 & 20 for G.726 at rate 32 kbps allowed values are 10 ,20 30 & 40 for G.729a allowed values are 10, 20 ,30 & 40 for G.729ab allowed values are 10, 20, 30 & 40 for clear channel allowed values are 10 and 20 for G.726 at rate 16 kbps allowed values are 10 ,20 30 & 40 for G.726 at rate 24 kbps allowed values are 10 ,20 30 & 40 for G.726 at rate 40 kbps allowed values are 10 ,20 30 & 40 for G.723 family allowed values are 30 & 60. Default is 30. for Lossless allowed values are 10 and 20 ")


class _VismRtpVadTimer_Type(Integer32):
    """Custom type vismRtpVadTimer based on Integer32"""
    defaultValue = 250

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 65535),
    )


_VismRtpVadTimer_Type.__name__ = "Integer32"
_VismRtpVadTimer_Object = MibTableColumn
vismRtpVadTimer = _VismRtpVadTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 10),
    _VismRtpVadTimer_Type()
)
vismRtpVadTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpVadTimer.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpVadTimer.setDescription("This attribute defines the hangover time for VAD (Voice Activity Detection) in milliseconds. Once the voice inactivity is detected, the gateway will wait for this duration before activating silence suppression. ")


class _VismRtpEcanEnable_Type(TruthValue):
    """Custom type vismRtpEcanEnable based on TruthValue"""
    defaultValue = 1


_VismRtpEcanEnable_Type.__name__ = "TruthValue"
_VismRtpEcanEnable_Object = MibTableColumn
vismRtpEcanEnable = _VismRtpEcanEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 11),
    _VismRtpEcanEnable_Type()
)
vismRtpEcanEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpEcanEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpEcanEnable.setDescription("This attribute defines whether Echo Cancellation has to be enabled on this connection. If it is set to 'true(1)', echo cancellation is enabled. If it is set to 'false(2)', echo cancellation is disabled. ")
_VismRtpTriRedundancy_Type = TruthValue
_VismRtpTriRedundancy_Object = MibTableColumn
vismRtpTriRedundancy = _VismRtpTriRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 12),
    _VismRtpTriRedundancy_Type()
)
vismRtpTriRedundancy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpTriRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpTriRedundancy.setDescription("This object tells whether the packets need to be sent in triplicates or not. If it is set to 'true(1)' the packets will be sent three times else will only be sent once (this is used for reliable links to save bandwidth). This object will override the card level object configuration vismVoIpTripleRedundancy(defined in CISCO-VISM-MODULE-MIB MIB). The default value is 'true(1)' if vismRtpDtmfTransport or vismRtpCasTransport is true, else 'false(2)'. ")


class _VismRtpDtmfTransport_Type(TruthValue):
    """Custom type vismRtpDtmfTransport based on TruthValue"""
    defaultValue = 1


_VismRtpDtmfTransport_Type.__name__ = "TruthValue"
_VismRtpDtmfTransport_Object = MibTableColumn
vismRtpDtmfTransport = _VismRtpDtmfTransport_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 13),
    _VismRtpDtmfTransport_Type()
)
vismRtpDtmfTransport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpDtmfTransport.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpDtmfTransport.setDescription("This attribute defines whether the DTMF (Dual Tone Multi Frequency) digits need to be transported to the other end-point. ")
_VismRtpCasTransport_Type = TruthValue
_VismRtpCasTransport_Object = MibTableColumn
vismRtpCasTransport = _VismRtpCasTransport_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 14),
    _VismRtpCasTransport_Type()
)
vismRtpCasTransport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpCasTransport.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpCasTransport.setDescription("This attribute defines whether the CAS(Channel Associated Signaling) bits need to be transported to the other endpoint. In the case of switching application, the CAS bits are backhauled to the Call Agent through xGCP-CAS protocol. Note that if the line signaling type is CAS the default value is 'true(1)', else the default value is 'false(2)'. ")


class _VismRtpVad_Type(TruthValue):
    """Custom type vismRtpVad based on TruthValue"""
    defaultValue = 2


_VismRtpVad_Type.__name__ = "TruthValue"
_VismRtpVad_Object = MibTableColumn
vismRtpVad = _VismRtpVad_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 15),
    _VismRtpVad_Type()
)
vismRtpVad.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpVad.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpVad.setDescription("This attribute defines whether the VAD has to be applied on this channel, upon detection of silence. For algorithms that do not have VAD standards, Cisco-proprietary VAD can be applied and the generic SID (Silence Information Descriptor) packet as specified in I.366.2 standards can be sent to the other end. When the codecType is clearChannel VAD has to be off. ")


class _VismRtpICSEnable_Type(TruthValue):
    """Custom type vismRtpICSEnable based on TruthValue"""
    defaultValue = 2


_VismRtpICSEnable_Type.__name__ = "TruthValue"
_VismRtpICSEnable_Object = MibTableColumn
vismRtpICSEnable = _VismRtpICSEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 16),
    _VismRtpICSEnable_Type()
)
vismRtpICSEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpICSEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpICSEnable.setDescription("This attribute is used to enable or disable the ICS(Idle Channel Suppression) for a connection. This can be specified while adding the connection and cannot be modified. When the ICS is enabled the DSP will look for the idle CAS (ABCD bits) pattern specified in ds0IdleCode in dsx0 MIB. If the idle pattern is present the DSP stops generating voice packets towards network side. By default the ds0IdleCode will be zero unless the user has configured it before adding the cid. If the ds0IdleCode is changed after the connection is added it will have no affect unless the card is reset. ")


class _VismRtpConnAlarmState_Type(Integer32):
    """Custom type vismRtpConnAlarmState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("failed", 2))
    )


_VismRtpConnAlarmState_Type.__name__ = "Integer32"
_VismRtpConnAlarmState_Object = MibTableColumn
vismRtpConnAlarmState = _VismRtpConnAlarmState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 17),
    _VismRtpConnAlarmState_Type()
)
vismRtpConnAlarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpConnAlarmState.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnAlarmState.setDescription("This attribute shows the alarm state of this connection. It is set to 'failed' if the connection is in alarm else will be set to 'active'. ")
_VismRtpRowStatus_Type = RowStatus
_VismRtpRowStatus_Object = MibTableColumn
vismRtpRowStatus = _VismRtpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 18),
    _VismRtpRowStatus_Type()
)
vismRtpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpRowStatus.setDescription("This object is used to create, modify or delete an entry. An entry can be created using the 'createAndGo' option. Before creating a RTP connection, the endpoint should have already been created. And the line signaling type should have been configured. For creating a RTP connection, vismRtpEndptNum, vismRtpLocPort, vismRtpRmtPort, vismRtpRmtIp and vismRtpCodecType need to be provided. For the other objects the default will be applied. The RowStatus would be set to 'active' by the agent while creating a RTP connection. While deleting a RTP connection the RowStaus will be set to 'destroy'. The RTP connection won't be deleted if there are still call going on the connection. ")


class _VismRtpLcn_Type(Integer32):
    """Custom type vismRtpLcn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismRtpLcn_Type.__name__ = "Integer32"
_VismRtpLcn_Object = MibTableColumn
vismRtpLcn = _VismRtpLcn_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 19),
    _VismRtpLcn_Type()
)
vismRtpLcn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpLcn.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpLcn.setDescription("This object is used to indicate the RTP related LCN (Logical channel number). Only the primary PVC (Permanent virtual circuit) is used for this object. ")


class _VismRtpFailReason_Type(Integer32):
    """Custom type vismRtpFailReason based on Integer32"""
    defaultValue = 4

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
        *(("self", 1),
          ("highLevel", 2),
          ("both", 3),
          ("notFail", 4))
    )


_VismRtpFailReason_Type.__name__ = "Integer32"
_VismRtpFailReason_Object = MibTableColumn
vismRtpFailReason = _VismRtpFailReason_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 20),
    _VismRtpFailReason_Type()
)
vismRtpFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpFailReason.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpFailReason.setDescription("This object is used to indicate the RTP failure reason. 'self' : fail because of non-PVC alarm. 'highLevel' : fail because of PVC alarm. 'both' : fail because of both PVC and non-PVC alarm. 'notFail' : no failure. ")


class _VismRtpPayloadType_Type(Integer32):
    """Custom type vismRtpPayloadType based on Integer32"""
    defaultValue = 256

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_VismRtpPayloadType_Type.__name__ = "Integer32"
_VismRtpPayloadType_Object = MibTableColumn
vismRtpPayloadType = _VismRtpPayloadType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 1, 1, 1, 21),
    _VismRtpPayloadType_Type()
)
vismRtpPayloadType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismRtpPayloadType.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpPayloadType.setDescription("This object specifies the payload type to be used, when adding connection(s) in VoIP Trunking. IANA (Internet assigned number Authority) values (0..95) are static payload and (96..127) are dynamic payload type. The values (128..255) are define here to accomodate any future extension, also 256 is chosen as a default value to avoid payload conflict bewteen gateways. The value of 256 indicate the DSP should use a assigned payload value for the codec. ")
_VismRtpBearerStatsGrp_ObjectIdentity = ObjectIdentity
vismRtpBearerStatsGrp = _VismRtpBearerStatsGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2)
)
_VismRtpBearerStatsTable_Object = MibTable
vismRtpBearerStatsTable = _VismRtpBearerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1)
)
if mibBuilder.loadTexts:
    vismRtpBearerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpBearerStatsTable.setDescription("This table contains the RTP bearer statistics.")
_VismRtpBearerStatsEntry_Object = MibTableRow
vismRtpBearerStatsEntry = _VismRtpBearerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1)
)
vismRtpBearerStatsEntry.setIndexNames(
    (0, "CISCO-WAN-RTP-CONN-MIB", "vismRtpConnNum"),
)
if mibBuilder.loadTexts:
    vismRtpBearerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpBearerStatsEntry.setDescription("An entry is implicitly created when a RTP connection is established. All the statistics in this table can not be modified by user. ")
_VismRtpPktsSent_Type = Counter32
_VismRtpPktsSent_Object = MibTableColumn
vismRtpPktsSent = _VismRtpPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 1),
    _VismRtpPktsSent_Type()
)
vismRtpPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpPktsSent.setDescription("This object shows the number of packets sent to network side. ")
_VismRtpPktsRcv_Type = Counter32
_VismRtpPktsRcv_Object = MibTableColumn
vismRtpPktsRcv = _VismRtpPktsRcv_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 2),
    _VismRtpPktsRcv_Type()
)
vismRtpPktsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpPktsRcv.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpPktsRcv.setDescription("This object shows the number of packets received from network side. ")
_VismRtpOctsSent_Type = Counter32
_VismRtpOctsSent_Object = MibTableColumn
vismRtpOctsSent = _VismRtpOctsSent_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 3),
    _VismRtpOctsSent_Type()
)
vismRtpOctsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpOctsSent.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpOctsSent.setDescription("This object shows the number of octets sent to network side. ")
_VismRtpOctsRcv_Type = Counter32
_VismRtpOctsRcv_Object = MibTableColumn
vismRtpOctsRcv = _VismRtpOctsRcv_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 4),
    _VismRtpOctsRcv_Type()
)
vismRtpOctsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpOctsRcv.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpOctsRcv.setDescription("This object shows the number of octets received from network side. ")
_VismRtpPktsLost_Type = Counter32
_VismRtpPktsLost_Object = MibTableColumn
vismRtpPktsLost = _VismRtpPktsLost_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 5),
    _VismRtpPktsLost_Type()
)
vismRtpPktsLost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpPktsLost.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpPktsLost.setDescription("This object shows the number of RTCP packets lost due to invalid connection mode. ")
_VismRtpCntsCleared_Type = TruthValue
_VismRtpCntsCleared_Object = MibTableColumn
vismRtpCntsCleared = _VismRtpCntsCleared_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 6),
    _VismRtpCntsCleared_Type()
)
vismRtpCntsCleared.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRtpCntsCleared.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpCntsCleared.setDescription("This object is used to clear all the above objects. ")
_VismRtpInterArrivalJitter_Type = Unsigned32
_VismRtpInterArrivalJitter_Object = MibTableColumn
vismRtpInterArrivalJitter = _VismRtpInterArrivalJitter_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 7),
    _VismRtpInterArrivalJitter_Type()
)
vismRtpInterArrivalJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpInterArrivalJitter.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpInterArrivalJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismRtpInterArrivalJitter.setReference("RFC3550")
if mibBuilder.loadTexts:
    vismRtpInterArrivalJitter.setDescription("This object provides the average interarrival jitter value between packets during a VoIP call. ")
_VismRtpLatency_Type = Unsigned32
_VismRtpLatency_Object = MibTableColumn
vismRtpLatency = _VismRtpLatency_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 1, 2, 1, 1, 8),
    _VismRtpLatency_Type()
)
vismRtpLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRtpLatency.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismRtpLatency.setReference("RFC3550")
if mibBuilder.loadTexts:
    vismRtpLatency.setDescription("The round trip delay for a voice packet to travel from the originating end of a VoIP call to the terminating end and back. ")
_VismRtpConnNotificationPrefix_ObjectIdentity = ObjectIdentity
vismRtpConnNotificationPrefix = _VismRtpConnNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 2)
)
_VismRtpConnNotifications_ObjectIdentity = ObjectIdentity
vismRtpConnNotifications = _VismRtpConnNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 2, 0)
)
_VismRtpConnMIBConformance_ObjectIdentity = ObjectIdentity
vismRtpConnMIBConformance = _VismRtpConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3)
)
_VismRtpConnMIBCompliances_ObjectIdentity = ObjectIdentity
vismRtpConnMIBCompliances = _VismRtpConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 1)
)
_VismRtpConnMIBGroups_ObjectIdentity = ObjectIdentity
vismRtpConnMIBGroups = _VismRtpConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 2)
)

# Managed Objects groups

vismRtpConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 2, 1)
)
vismRtpConnGroup.setObjects(
      *(("CISCO-WAN-RTP-CONN-MIB", "vismRtpEndptNum"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpLocPort"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpRmtIp"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpRmtPort"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpConnMode"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpBearerTos"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpCodecType"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpPktPeriod"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpVadTimer"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpEcanEnable"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpTriRedundancy"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpDtmfTransport"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpCasTransport"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpVad"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpICSEnable"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpConnAlarmState"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpRowStatus"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpLcn"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpFailReason"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpPayloadType"))
)
if mibBuilder.loadTexts:
    vismRtpConnGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpConnGroup.setDescription("This group contains objects related to configuration of RTP connections. ")

vismRtpBearerStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 2, 2)
)
vismRtpBearerStatsGroup.setObjects(
      *(("CISCO-WAN-RTP-CONN-MIB", "vismRtpPktsSent"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpPktsRcv"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpOctsSent"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpOctsRcv"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpPktsLost"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpCntsCleared"))
)
if mibBuilder.loadTexts:
    vismRtpBearerStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpBearerStatsGroup.setDescription("This group contains counters for each RTP connection. ")

vismRtpBearerStatsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 2, 3)
)
vismRtpBearerStatsGroupSup1.setObjects(
      *(("CISCO-WAN-RTP-CONN-MIB", "vismRtpInterArrivalJitter"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpLatency"))
)
if mibBuilder.loadTexts:
    vismRtpBearerStatsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    vismRtpBearerStatsGroupSup1.setDescription("This group is a supplement for vismRtpBearerStatsGroup and contains statistics for each RTP connection. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

vismRtpConnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 1, 1)
)
vismRtpConnMIBCompliance.setObjects(
      *(("CISCO-WAN-RTP-CONN-MIB", "vismRtpConnGroup"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpBearerStatsGroup"))
)
if mibBuilder.loadTexts:
    vismRtpConnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vismRtpConnMIBCompliance.setDescription(" The complaince statement for RTP connection group which implements vismRtpConnGrp MIB.")

vismRtpConnMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 20, 3, 1, 2)
)
vismRtpConnMIBComplianceRev1.setObjects(
      *(("CISCO-WAN-RTP-CONN-MIB", "vismRtpConnGroup"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpBearerStatsGroup"),
        ("CISCO-WAN-RTP-CONN-MIB", "vismRtpBearerStatsGroupSup1"))
)
if mibBuilder.loadTexts:
    vismRtpConnMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vismRtpConnMIBComplianceRev1.setDescription(" The complaince statement for RTP connection group which implements vismRtpConnGrp MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-RTP-CONN-MIB",
    **{"ciscoWanRtpConnMIB": ciscoWanRtpConnMIB,
       "ciscoWanRtpConnMIBObjects": ciscoWanRtpConnMIBObjects,
       "vismRtpConnGrp": vismRtpConnGrp,
       "vismRtpConnGrpTable": vismRtpConnGrpTable,
       "vismRtpConnGrpEntry": vismRtpConnGrpEntry,
       "vismRtpConnNum": vismRtpConnNum,
       "vismRtpEndptNum": vismRtpEndptNum,
       "vismRtpLocPort": vismRtpLocPort,
       "vismRtpRmtIp": vismRtpRmtIp,
       "vismRtpRmtPort": vismRtpRmtPort,
       "vismRtpConnMode": vismRtpConnMode,
       "vismRtpBearerTos": vismRtpBearerTos,
       "vismRtpCodecType": vismRtpCodecType,
       "vismRtpPktPeriod": vismRtpPktPeriod,
       "vismRtpVadTimer": vismRtpVadTimer,
       "vismRtpEcanEnable": vismRtpEcanEnable,
       "vismRtpTriRedundancy": vismRtpTriRedundancy,
       "vismRtpDtmfTransport": vismRtpDtmfTransport,
       "vismRtpCasTransport": vismRtpCasTransport,
       "vismRtpVad": vismRtpVad,
       "vismRtpICSEnable": vismRtpICSEnable,
       "vismRtpConnAlarmState": vismRtpConnAlarmState,
       "vismRtpRowStatus": vismRtpRowStatus,
       "vismRtpLcn": vismRtpLcn,
       "vismRtpFailReason": vismRtpFailReason,
       "vismRtpPayloadType": vismRtpPayloadType,
       "vismRtpBearerStatsGrp": vismRtpBearerStatsGrp,
       "vismRtpBearerStatsTable": vismRtpBearerStatsTable,
       "vismRtpBearerStatsEntry": vismRtpBearerStatsEntry,
       "vismRtpPktsSent": vismRtpPktsSent,
       "vismRtpPktsRcv": vismRtpPktsRcv,
       "vismRtpOctsSent": vismRtpOctsSent,
       "vismRtpOctsRcv": vismRtpOctsRcv,
       "vismRtpPktsLost": vismRtpPktsLost,
       "vismRtpCntsCleared": vismRtpCntsCleared,
       "vismRtpInterArrivalJitter": vismRtpInterArrivalJitter,
       "vismRtpLatency": vismRtpLatency,
       "vismRtpConnNotificationPrefix": vismRtpConnNotificationPrefix,
       "vismRtpConnNotifications": vismRtpConnNotifications,
       "vismRtpConnMIBConformance": vismRtpConnMIBConformance,
       "vismRtpConnMIBCompliances": vismRtpConnMIBCompliances,
       "vismRtpConnMIBCompliance": vismRtpConnMIBCompliance,
       "vismRtpConnMIBComplianceRev1": vismRtpConnMIBComplianceRev1,
       "vismRtpConnMIBGroups": vismRtpConnMIBGroups,
       "vismRtpConnGroup": vismRtpConnGroup,
       "vismRtpBearerStatsGroup": vismRtpBearerStatsGroup,
       "vismRtpBearerStatsGroupSup1": vismRtpBearerStatsGroupSup1}
)
