# SNMP MIB module (CISCO-VISM-ATM-TRUNK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-ATM-TRUNK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:57 2026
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

(vismChanGrp,
 voice) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "vismChanGrp",
    "voice")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVismAtmTrunkMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 87)
)
if mibBuilder.loadTexts:
    ciscoVismAtmTrunkMIB.setRevisions(
        ("2004-04-14 00:00",
         "2004-02-05 00:00",
         "2003-12-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismAtmTrunkMIB.setLastUpdated("200404140000Z")
if mibBuilder.loadTexts:
    ciscoVismAtmTrunkMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismAtmTrunkMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismAtmTrunkMIB.setDescription("The MIB module contain the Bearer and CID (Channel Identifier) connection information.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismAal2CidGrp_ObjectIdentity = ObjectIdentity
vismAal2CidGrp = _VismAal2CidGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4)
)
_VismAal2CidCnfTable_Object = MibTable
vismAal2CidCnfTable = _VismAal2CidCnfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1)
)
if mibBuilder.loadTexts:
    vismAal2CidCnfTable.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidCnfTable.setDescription("This table is defined to establish the binding between an endpoint and a PVC/CID pair in the case of AAL2 adaptation. This table is created and used in trunking mode VISM application only. The maximum number of CIDs that can be configured depends on the current codec template being used as represented by vismAppliedTemplate object. The signaling type of the line has to be configured before adding any CID on that line. ")
_VismAal2CidEntry_Object = MibTableRow
vismAal2CidEntry = _VismAal2CidEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1)
)
vismAal2CidEntry.setIndexNames(
    (0, "CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidLcn"),
    (0, "CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidNum"),
)
if mibBuilder.loadTexts:
    vismAal2CidEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidEntry.setDescription("Identifies an entry for vismAal2CidCnfTable. ")


class _VismAal2CidNum_Type(Integer32):
    """Custom type vismAal2CidNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8, 255),
    )


_VismAal2CidNum_Type.__name__ = "Integer32"
_VismAal2CidNum_Object = MibTableColumn
vismAal2CidNum = _VismAal2CidNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 1),
    _VismAal2CidNum_Type()
)
vismAal2CidNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismAal2CidNum.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidNum.setDescription("This attribute defines part of the index for this table. vismAal2CidNum is the CID of a voice channel. CID has to be the same at both endpoints for a connection. CID is unique only within the context of a Virtual Circuit (PVC or SVC). ")


class _VismAal2CidLcn_Type(Integer32):
    """Custom type vismAal2CidLcn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismAal2CidLcn_Type.__name__ = "Integer32"
_VismAal2CidLcn_Object = MibTableColumn
vismAal2CidLcn = _VismAal2CidLcn_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 2),
    _VismAal2CidLcn_Type()
)
vismAal2CidLcn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismAal2CidLcn.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidLcn.setDescription("This attribute defines part of the index for the vismAal2CidCnfTable. Since CID is unique to a PVC, a combination of LCN and CID uniquely identifies a voice connection. This field refers to vismCnfChanNum defined in vismChanCnfGrp of CISCO-VISM-CONN-MIB MIB. ")


class _VismAal2EndptNum_Type(Integer32):
    """Custom type vismAal2EndptNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismAal2EndptNum_Type.__name__ = "Integer32"
_VismAal2EndptNum_Object = MibTableColumn
vismAal2EndptNum = _VismAal2EndptNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 3),
    _VismAal2EndptNum_Type()
)
vismAal2EndptNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2EndptNum.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2EndptNum.setDescription("This attribute defines the endpoint number to which this CID is associated. It is the same as mgEndpointNumber defined in mgEndpointTable of CISCO-WAN-MG-MIB MIB. ")


class _VismAal2CidRowStatus_Type(Integer32):
    """Custom type vismAal2CidRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("createAndGo", 4),
          ("destroy", 6))
    )


_VismAal2CidRowStatus_Type.__name__ = "Integer32"
_VismAal2CidRowStatus_Object = MibTableColumn
vismAal2CidRowStatus = _VismAal2CidRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 4),
    _VismAal2CidRowStatus_Type()
)
vismAal2CidRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidRowStatus.setDescription("This variable allows to add or delete a CID. A CID can only be added or deleted. Once added, modifying an entry is not allowed. 'createAndGo': Use this to add an entry in this table. 'active': This values is returned, once the row is created. 'destroy': Use this to delete an entry from this table. ")
_VismAal2CidType3Redundancy_Type = TruthValue
_VismAal2CidType3Redundancy_Object = MibTableColumn
vismAal2CidType3Redundancy = _VismAal2CidType3Redundancy_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 5),
    _VismAal2CidType3Redundancy_Type()
)
vismAal2CidType3Redundancy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidType3Redundancy.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidType3Redundancy.setDescription("This attribute defines whether the triple redundancy is supported for type 3 packets in AAL2 for this channel. When Triple redundancy is enabled for a channel, the Type 3 packets (CAS bits, dialled digits and user state control packets) are transmitted in triplicates with an interval defined as per the standards I.366.2. For channels which are quite reliable, triple redundancy can be disabled in order to save the bandwidth and the processing overheads. The default value of this object is 'true(1)' if either vismAal2CidCasTransport or vismAal2CidDtmfTransport is 'true(1)', otherwise the default value is 'false(2)'. ")


class _VismAal2CidVad_Type(TruthValue):
    """Custom type vismAal2CidVad based on TruthValue"""
    defaultValue = 2


_VismAal2CidVad_Type.__name__ = "TruthValue"
_VismAal2CidVad_Object = MibTableColumn
vismAal2CidVad = _VismAal2CidVad_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 6),
    _VismAal2CidVad_Type()
)
vismAal2CidVad.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidVad.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidVad.setDescription("This attribute defines whether the VAD (Voice Activity Detection) has to be applied on this channel, upon detection of silence. For algorithms that do not have VAD standards, Cisco-proprietary VAD can be applied and the generic SID(Silence Information Descriptor) packet as specified in I.366.2 standards can be sent to the other end. When the codec specify in vismAal2CidCodecType is 'clearChannel' VAD has to be off. ")


class _VismAal2CidProfileType_Type(Integer32):
    """Custom type vismAal2CidProfileType based on Integer32"""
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
        *(("itu", 1),
          ("atm", 2),
          ("custom", 3),
          ("none", 4))
    )


_VismAal2CidProfileType_Type.__name__ = "Integer32"
_VismAal2CidProfileType_Object = MibTableColumn
vismAal2CidProfileType = _VismAal2CidProfileType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 7),
    _VismAal2CidProfileType_Type()
)
vismAal2CidProfileType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidProfileType.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidProfileType.setDescription("This attribute defines the profile type. The profile type defines which group of the profile tables the profile number should correspond to. There are three possible groups: 'itu' - corresponding to the tables in ITU format in the profile is being used. 'atm' - This is not supported 'custom' - VISM specific custom profiles. ")


class _VismAal2CidProfileNum_Type(Integer32):
    """Custom type vismAal2CidProfileNum based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismAal2CidProfileNum_Type.__name__ = "Integer32"
_VismAal2CidProfileNum_Object = MibTableColumn
vismAal2CidProfileNum = _VismAal2CidProfileNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 8),
    _VismAal2CidProfileNum_Type()
)
vismAal2CidProfileNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidProfileNum.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidProfileNum.setDescription("This attribute defines the profile number. A profile is a set of entries, where each entry specifies an encoding format with a UUI(User-to-User Indication) range and length. This set defines a mapping that informs the receiver of a Type 1 packet how to interpret the packet contents, i.e. which encoding format in the profile is being used. ")


class _VismAal2CidCodecType_Type(Integer32):
    """Custom type vismAal2CidCodecType based on Integer32"""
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


_VismAal2CidCodecType_Type.__name__ = "Integer32"
_VismAal2CidCodecType_Object = MibTableColumn
vismAal2CidCodecType = _VismAal2CidCodecType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 9),
    _VismAal2CidCodecType_Type()
)
vismAal2CidCodecType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidCodecType.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidCodecType.setDescription("This attribute defines the codec Type used for the connection. 'g711u' represents PCMU with 64 kbps. 'g711a' represents PCMA with 64 kbps. 'g726r32000' represents G.726 at rate 32 kbps 'g726r16000' represents G.726 at rate 16 kbps 'g726r24000' represents G.726 at rate 24 kbps 'g726r40000' represents G.726 at rate 40 kbps 'g729a' represents G.729 Annex A algorithm. 'g729ab' represents G.729 Annex A and Annex B algorithm. 'clearChannel' represents CCD with 64 kbps. 'g723h' represents G.723.1-H at rate 6.3kbps. 'g723ah' represents G.723.1-H at rate 6.3kbps with Silence Supression ON. 'g723l' represents G.723.1-L at rate 5.3kbps. 'g723al' represents G.723.1-L at rate 5.3kbps with Silence Supression ON. 'lossless' represents Lossless Note : 1. When codec type is 'clearChannel', vismAal2CidProfileType and vismAal2CidProfileNum are not applicable and will be ignored. 2. Value 10 is RESERVED. ")


class _VismAal2CidDtmfTransport_Type(TruthValue):
    """Custom type vismAal2CidDtmfTransport based on TruthValue"""
    defaultValue = 1


_VismAal2CidDtmfTransport_Type.__name__ = "TruthValue"
_VismAal2CidDtmfTransport_Object = MibTableColumn
vismAal2CidDtmfTransport = _VismAal2CidDtmfTransport_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 10),
    _VismAal2CidDtmfTransport_Type()
)
vismAal2CidDtmfTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidDtmfTransport.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidDtmfTransport.setDescription("This attribute defines whether the DTMF (Dual Tone Multi Frequency) digits need to be transported to the other end-point. ")
_VismAal2CidCasTransport_Type = TruthValue
_VismAal2CidCasTransport_Object = MibTableColumn
vismAal2CidCasTransport = _VismAal2CidCasTransport_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 11),
    _VismAal2CidCasTransport_Type()
)
vismAal2CidCasTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidCasTransport.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidCasTransport.setDescription("This attribute defines whether the CAS(Channel Associated Signaling) bits need to be transported to the other endpoint. In the case of switching application, the CAS bits are backhauled to the call agent through xGCP(Gateway Control Protocol)-CAS protocol. Note that if the line signaling type is CAS the default value is 'true(1)', else the default value is 'false(2)'. ")


class _VismAal2CidEcanEnable_Type(TruthValue):
    """Custom type vismAal2CidEcanEnable based on TruthValue"""
    defaultValue = 1


_VismAal2CidEcanEnable_Type.__name__ = "TruthValue"
_VismAal2CidEcanEnable_Object = MibTableColumn
vismAal2CidEcanEnable = _VismAal2CidEcanEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 12),
    _VismAal2CidEcanEnable_Type()
)
vismAal2CidEcanEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidEcanEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidEcanEnable.setDescription("This attribute defines whether Echo Cancellation has to be enabled on this connection. If it is set to 'true(1)', echo cancellation is enabled. If it is set to 'false(2)', echo cancellation is disabled. ")


class _VismAal2InitVadTimer_Type(Integer32):
    """Custom type vismAal2InitVadTimer based on Integer32"""
    defaultValue = 250

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(250, 65535),
    )


_VismAal2InitVadTimer_Type.__name__ = "Integer32"
_VismAal2InitVadTimer_Object = MibTableColumn
vismAal2InitVadTimer = _VismAal2InitVadTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 13),
    _VismAal2InitVadTimer_Type()
)
vismAal2InitVadTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2InitVadTimer.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2InitVadTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismAal2InitVadTimer.setDescription("This attribute defines the hangover time for VAD. Once the voice inactivity is detected, the gateway will wait for this duration before activating silence suppression. ")


class _VismAal2CnfPktPeriod_Type(Integer32):
    """Custom type vismAal2CnfPktPeriod based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(5,
              10,
              20,
              30,
              40)
        )
    )
    namedValues = NamedValues(
        *(("five", 5),
          ("ten", 10),
          ("twenty", 20),
          ("thirty", 30),
          ("fourty", 40))
    )


_VismAal2CnfPktPeriod_Type.__name__ = "Integer32"
_VismAal2CnfPktPeriod_Object = MibTableColumn
vismAal2CnfPktPeriod = _VismAal2CnfPktPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 14),
    _VismAal2CnfPktPeriod_Type()
)
vismAal2CnfPktPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CnfPktPeriod.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CnfPktPeriod.setReference("ITU specification I.366.2 annex P.")
if mibBuilder.loadTexts:
    vismAal2CnfPktPeriod.setDescription(" This object is used to configure the packetization period for a given codec. This packetization period has to be a valid entry in the profile table. Profile type and number identify a unique profile table and one codec type in this table might have one or more packetization period. This is applicable only if the vismAal2CidCodecType is 'g729a'. The configurable values for 'g729a' are 10,20,30 & 40. If a CID entry is configured with a codec other than 'g729a' then the user cannot configure the pkt period for that codec and the pkt period is picked from the profile table. Hence when we do get/walk on this entry/table any one of the above values could be returned. ")


class _VismAal2CidICSEnable_Type(TruthValue):
    """Custom type vismAal2CidICSEnable based on TruthValue"""
    defaultValue = 2


_VismAal2CidICSEnable_Type.__name__ = "TruthValue"
_VismAal2CidICSEnable_Object = MibTableColumn
vismAal2CidICSEnable = _VismAal2CidICSEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 15),
    _VismAal2CidICSEnable_Type()
)
vismAal2CidICSEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidICSEnable.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidICSEnable.setDescription(" This object is used to enable or disable the ICS(Idle Channel Suppression) for a CID. This can be specified while adding the CID and cannot be modified. When the Idle Channel Suppression is enabled the DSP will look for the idle CAS (ABCD bits) pattern specified in ds0IdleCode in CISCO-VISM-DSX0-MIB MIB. If the idle pattern is present the DSP stops generating voice packets towards ATM side. By default the ds0IdleCode will be zero unless the user has configured it before adding the CID. If the ds0IdleCode is changed after the CID is added it will have no affect unless the card is reset. ICS is applicable only for trunking application, in case of switching there is no need for ICS as the calls are teared down and set up dynamically. ")


class _VismAal2CidState_Type(Integer32):
    """Custom type vismAal2CidState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cidStateActive", 1),
          ("cidStateFailed", 2))
    )


_VismAal2CidState_Type.__name__ = "Integer32"
_VismAal2CidState_Object = MibTableColumn
vismAal2CidState = _VismAal2CidState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 16),
    _VismAal2CidState_Type()
)
vismAal2CidState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismAal2CidState.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidState.setDescription("Indicates the state of the CID. 'cidStateActive' : The CID is in service and operational. 'cidStateFailed' : The CID is in service but not operational, e.g. because the PVC that the CID belongs to is receiving F5(Operation, Administration and Maintenance Flow) level alarm. When VISM sees alarm on a CID (network side) sets this object to 'cidStateFailed', and an AIS will be sent on the ds0(Time Division Multiplexed voice channel) that this CID corresponds to. If the whole PVC is in alarm then all the CIDs on that PVC will be set to 'cidStateFailed', trapVismChanFailed trap will be sent and all the ds0's that corresponds to each of the CIDs on this PVC will be in alarm. If VISM sees an alarm on a ds0 in a line then an RAI(Remote Alarm Indication) will be sent on the CID that corresponds to this ds0, however the CID will not be put in failed state. ")


class _VismAal2CidFailReason_Type(Integer32):
    """Custom type vismAal2CidFailReason based on Integer32"""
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


_VismAal2CidFailReason_Type.__name__ = "Integer32"
_VismAal2CidFailReason_Object = MibTableColumn
vismAal2CidFailReason = _VismAal2CidFailReason_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 17),
    _VismAal2CidFailReason_Type()
)
vismAal2CidFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismAal2CidFailReason.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidFailReason.setDescription("This object is used to indicate the CID failure reason. 'self': fail because of non-PVC alarm 'highLevel': fail because of PVC alarm 'both': fail because of both PVC and non-PVC alarm 'notFail': not fail ")


class _VismAal2CidAdminState_Type(Integer32):
    """Custom type vismAal2CidAdminState based on Integer32"""
    defaultValue = 1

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
        *(("cidPendingInService", 1),
          ("cidInService", 2),
          ("cidCommandedOutOfService", 3),
          ("cidPendingOutOfService", 4),
          ("cidUnknownState", 5))
    )


_VismAal2CidAdminState_Type.__name__ = "Integer32"
_VismAal2CidAdminState_Object = MibTableColumn
vismAal2CidAdminState = _VismAal2CidAdminState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 4, 1, 1, 18),
    _VismAal2CidAdminState_Type()
)
vismAal2CidAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAal2CidAdminState.setStatus("current")
if mibBuilder.loadTexts:
    vismAal2CidAdminState.setDescription("This attribute defines the operational administrative state of the bearer connection. cidInService: This is an operational state of the bearer connection where it is ready to transmit/receive data/voice packets. The user can take the bearer connection into cidInService. cidCommandedOutOfService: This is an operational state of the bearer connection where it is not ready to transmit/receive data/voice packets. The user can take the bearer connection into cidPendingOutOfService. cidPendingInService: It is a transient state. In this state the bearer connection is waiting for the user to transition it to the cidInService state. This value cannot be specified in a management protocol set operation. cidPendingOutOfService: It is a transient state. In this state the bearer connection is waiting for the user to transition it to the cidOutOfService state. This value cannot be specified in a management protocol set operation. cidUnknownState: This is an abnormal state of the bearer connection. This state would indicate to the user that there is some data integrity issue on the bearer administrative state. ")
_BearerConnGrp_ObjectIdentity = ObjectIdentity
bearerConnGrp = _BearerConnGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9)
)
_BearerConnTable_Object = MibTable
bearerConnTable = _BearerConnTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1)
)
if mibBuilder.loadTexts:
    bearerConnTable.setStatus("current")
if mibBuilder.loadTexts:
    bearerConnTable.setDescription("This table describes the statistical information available on a per-bearer connection basis. These values are applicable equally to an endpoint. ")
_BearerConnEntry_Object = MibTableRow
bearerConnEntry = _BearerConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1)
)
bearerConnEntry.setIndexNames(
    (0, "CISCO-VISM-ATM-TRUNK-MIB", "bearerEndptNum"),
)
if mibBuilder.loadTexts:
    bearerConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    bearerConnEntry.setDescription(" Each entry in this table corresponds to a bearer connection, that was setup by binding an endpoint with a VC(Virtual channel)/CID pair, either through CLI or SNMP. The statistical counters in this table are generic voice quality parameters that are equally applicable in all types of Voice Over Packet adapations (VoIP, VoAAL1 and VoAAL2). However, they are maintained only in the PVC(Permanent virtual circuit) trunking model because, these counters get reset in the switching model on a per call basis. The entries in this table are implicitly created/deleted at the time of creation/deletion of entries in the vismAal2CidCnfTable. ")


class _BearerEndptNum_Type(Integer32):
    """Custom type bearerEndptNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_BearerEndptNum_Type.__name__ = "Integer32"
_BearerEndptNum_Object = MibTableColumn
bearerEndptNum = _BearerEndptNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 1),
    _BearerEndptNum_Type()
)
bearerEndptNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerEndptNum.setStatus("current")
if mibBuilder.loadTexts:
    bearerEndptNum.setDescription("This attribute defines the index for the Bearer Connection Table. This refers to the same value as the index to the mgEndpointTable ie. mgEndpointNumber. This is define in CISCO-WAN-MG-MIB MIB. ")
_BearerCid_Type = Integer32
_BearerCid_Object = MibTableColumn
bearerCid = _BearerCid_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 2),
    _BearerCid_Type()
)
bearerCid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCid.setStatus("current")
if mibBuilder.loadTexts:
    bearerCid.setDescription("This attribute defines the CID associated with this bearer connection. This refers to the same value as vismAal2CidNum in the vismAal2CidCnfTable. ")


class _BearerLcn_Type(Integer32):
    """Custom type bearerLcn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_BearerLcn_Type.__name__ = "Integer32"
_BearerLcn_Object = MibTableColumn
bearerLcn = _BearerLcn_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 3),
    _BearerLcn_Type()
)
bearerLcn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerLcn.setStatus("current")
if mibBuilder.loadTexts:
    bearerLcn.setDescription("This attribute defines the PVC or LCN(Logical Channel Number) number to which this bearer connection is associated with. This refers to the same value as in vismCnfChanNum in vismChanCnfGrp table. This is define in CISCO-VISM-CONN-MIB MIB. ")
_BearerSentPkts_Type = Counter32
_BearerSentPkts_Object = MibTableColumn
bearerSentPkts = _BearerSentPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 4),
    _BearerSentPkts_Type()
)
bearerSentPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerSentPkts.setStatus("current")
if mibBuilder.loadTexts:
    bearerSentPkts.setDescription("This attribute defines the count of packets sent towards the network since this connection setup. ")
_BearerRcvdPkts_Type = Counter32
_BearerRcvdPkts_Object = MibTableColumn
bearerRcvdPkts = _BearerRcvdPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 5),
    _BearerRcvdPkts_Type()
)
bearerRcvdPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerRcvdPkts.setStatus("current")
if mibBuilder.loadTexts:
    bearerRcvdPkts.setDescription("This attribute defines the count of packets received from the network since this connection setup. ")
_BearerSentOctets_Type = Counter32
_BearerSentOctets_Object = MibTableColumn
bearerSentOctets = _BearerSentOctets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 6),
    _BearerSentOctets_Type()
)
bearerSentOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerSentOctets.setStatus("current")
if mibBuilder.loadTexts:
    bearerSentOctets.setDescription("This attribute defines the count of bytes sent towards the network since this connection setup. ")
_BearerRcvdOctets_Type = Counter32
_BearerRcvdOctets_Object = MibTableColumn
bearerRcvdOctets = _BearerRcvdOctets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 7),
    _BearerRcvdOctets_Type()
)
bearerRcvdOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerRcvdOctets.setStatus("current")
if mibBuilder.loadTexts:
    bearerRcvdOctets.setDescription("This attribute defines the count of bytes received from the network since this connection setup. ")
_BearerLostPkts_Type = Counter32
_BearerLostPkts_Object = MibTableColumn
bearerLostPkts = _BearerLostPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 8),
    _BearerLostPkts_Type()
)
bearerLostPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerLostPkts.setStatus("current")
if mibBuilder.loadTexts:
    bearerLostPkts.setDescription("This attribute defines the count of packets lost in the egress direction (from the network). This is a computed number based on the expected number of packets and the actual number of packets arrived from the network. ")
_BearerJitter_Type = Integer32
_BearerJitter_Object = MibTableColumn
bearerJitter = _BearerJitter_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 9),
    _BearerJitter_Type()
)
bearerJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerJitter.setStatus("current")
if mibBuilder.loadTexts:
    bearerJitter.setUnits("milliseconds")
if mibBuilder.loadTexts:
    bearerJitter.setDescription("This attribute defines the jitter (a.k.a interarrival jitter) This value is determined by the DSP(Digital Signal Processing) and obtained by the HOST processor upon querying the DSP on a periodic basis. ")
_BearerLatency_Type = Integer32
_BearerLatency_Object = MibTableColumn
bearerLatency = _BearerLatency_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 10),
    _BearerLatency_Type()
)
bearerLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerLatency.setStatus("current")
if mibBuilder.loadTexts:
    bearerLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    bearerLatency.setDescription("This attribute defines the latency (a.k.a end-to-end average transmission delay for a voice packet). ")
_BearerAal2ExtAISCnts_Type = Counter32
_BearerAal2ExtAISCnts_Object = MibTableColumn
bearerAal2ExtAISCnts = _BearerAal2ExtAISCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 11),
    _BearerAal2ExtAISCnts_Type()
)
bearerAal2ExtAISCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerAal2ExtAISCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerAal2ExtAISCnts.setReference("ITU-T Rec. M.20 sec. 5.4.2 a")
if mibBuilder.loadTexts:
    bearerAal2ExtAISCnts.setDescription(" This object contains the number of external AIS (Alarm Indication Signal) AAL2 Type3 packets received. External AIS - is associated with a maintenance alarm detected on a defective maintenance span, that is transmitted in the direction of the defect as a substitute for normal signal. The purpose is to show the downstream entities that a defect has been identified and to prevent other maintenance alrams consequent to this first defect. External AIS bit stream is represented by an all 1's signal. ")
_BearerAal2ExtRAICnts_Type = Counter32
_BearerAal2ExtRAICnts_Object = MibTableColumn
bearerAal2ExtRAICnts = _BearerAal2ExtRAICnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 12),
    _BearerAal2ExtRAICnts_Type()
)
bearerAal2ExtRAICnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerAal2ExtRAICnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerAal2ExtRAICnts.setReference("ITU-T Rec. G.704 section 2.1.3.1.3")
if mibBuilder.loadTexts:
    bearerAal2ExtRAICnts.setDescription("This object contains the number of external RAI (Remote Alarm Indication) AAL2 Type3 packets received. External RAI - is a signal that is transmitted upstream from an entity that has detected defects persisting long enough to constitute a received signal failure. Its purpose is to report in the backward direction that there is an interruption of service in the forward direction. ")
_BearerAal2ConnAISCnts_Type = Counter32
_BearerAal2ConnAISCnts_Object = MibTableColumn
bearerAal2ConnAISCnts = _BearerAal2ConnAISCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 13),
    _BearerAal2ConnAISCnts_Type()
)
bearerAal2ConnAISCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerAal2ConnAISCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerAal2ConnAISCnts.setReference("ITU-T Rec. I.610 sec 6.2.2.1.1.1")
if mibBuilder.loadTexts:
    bearerAal2ConnAISCnts.setDescription("This object contains the number of external Conn AIS AAL2 Type2 packets received. External Conn AIS - is transmitted in the downstream direction from the AAL Type 2 connecting point that first detects a defect affecting the AAL Type 2 connection; this includes defects indicated by lower layers. ")
_BearerAal2ConnRDICnts_Type = Counter32
_BearerAal2ConnRDICnts_Object = MibTableColumn
bearerAal2ConnRDICnts = _BearerAal2ConnRDICnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 14),
    _BearerAal2ConnRDICnts_Type()
)
bearerAal2ConnRDICnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerAal2ConnRDICnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerAal2ConnRDICnts.setDescription(" This object contains the number of external Conn RDI(Remote Defect Indication) AAL2 Type2 packets received. External Conn RDI - is a signal transmitted upstream by an AAL Type 2 endpoint that is in an alarm state as the result of having received an AAL Type2 connection AIS or having detected a defect that affects the AAL Type2 connection. ")


class _BearerCntClrButton_Type(Integer32):
    """Custom type bearerCntClrButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noaction", 1),
          ("clear", 2))
    )


_BearerCntClrButton_Type.__name__ = "Integer32"
_BearerCntClrButton_Object = MibTableColumn
bearerCntClrButton = _BearerCntClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 15),
    _BearerCntClrButton_Type()
)
bearerCntClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bearerCntClrButton.setStatus("current")
if mibBuilder.loadTexts:
    bearerCntClrButton.setDescription(" This object is used to clear bearerSentPkts, bearerRcvdPkts, bearerSentOctets, and bearerRcvdOctets. ")


class _BearerPeakXmtCellRate_Type(Unsigned32):
    """Custom type bearerPeakXmtCellRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_BearerPeakXmtCellRate_Type.__name__ = "Unsigned32"
_BearerPeakXmtCellRate_Object = MibTableColumn
bearerPeakXmtCellRate = _BearerPeakXmtCellRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 16),
    _BearerPeakXmtCellRate_Type()
)
bearerPeakXmtCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerPeakXmtCellRate.setStatus("current")
if mibBuilder.loadTexts:
    bearerPeakXmtCellRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    bearerPeakXmtCellRate.setDescription("Peak transmit ATM cell rate is the ATM cells required to transmit peak AAL2 packets on a CID per second since midnight as per system time; the peak cell rate gets cleared every 24 hours at midnight as per system time. ")


class _BearerCurrentXmtCellRate_Type(Unsigned32):
    """Custom type bearerCurrentXmtCellRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_BearerCurrentXmtCellRate_Type.__name__ = "Unsigned32"
_BearerCurrentXmtCellRate_Object = MibTableColumn
bearerCurrentXmtCellRate = _BearerCurrentXmtCellRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 17),
    _BearerCurrentXmtCellRate_Type()
)
bearerCurrentXmtCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentXmtCellRate.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentXmtCellRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    bearerCurrentXmtCellRate.setDescription("Current transmit ATM cell rate is the ATM cells required to transmit current AAL2 packets on a CID per second. ")


class _BearerPeakRcvCellRate_Type(Unsigned32):
    """Custom type bearerPeakRcvCellRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_BearerPeakRcvCellRate_Type.__name__ = "Unsigned32"
_BearerPeakRcvCellRate_Object = MibTableColumn
bearerPeakRcvCellRate = _BearerPeakRcvCellRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 18),
    _BearerPeakRcvCellRate_Type()
)
bearerPeakRcvCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerPeakRcvCellRate.setStatus("current")
if mibBuilder.loadTexts:
    bearerPeakRcvCellRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    bearerPeakRcvCellRate.setDescription("Peak receive ATM cell rate is the ATM cells required to receive peak AAL2 packets on a CID per second since midnight as per system time; the peak cell rate gets cleared every 24 hours at midnight as per system time. ")


class _BearerCurrentRcvCellRate_Type(Unsigned32):
    """Custom type bearerCurrentRcvCellRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_BearerCurrentRcvCellRate_Type.__name__ = "Unsigned32"
_BearerCurrentRcvCellRate_Object = MibTableColumn
bearerCurrentRcvCellRate = _BearerCurrentRcvCellRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 19),
    _BearerCurrentRcvCellRate_Type()
)
bearerCurrentRcvCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentRcvCellRate.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentRcvCellRate.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    bearerCurrentRcvCellRate.setDescription("Current receive ATM cell rate is the ATM cells required to receive current AAL2 packets on a CID per second. ")
_BearerCurrentExtAISRcvCnts_Type = Counter32
_BearerCurrentExtAISRcvCnts_Object = MibTableColumn
bearerCurrentExtAISRcvCnts = _BearerCurrentExtAISRcvCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 20),
    _BearerCurrentExtAISRcvCnts_Type()
)
bearerCurrentExtAISRcvCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentExtAISRcvCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentExtAISRcvCnts.setDescription("This object contains the count of external AIS AAL2 (Type 2) received on this bearerEndptNum since its creation. ")
_BearerCurrentExtRAIRcvCnts_Type = Counter32
_BearerCurrentExtRAIRcvCnts_Object = MibTableColumn
bearerCurrentExtRAIRcvCnts = _BearerCurrentExtRAIRcvCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 21),
    _BearerCurrentExtRAIRcvCnts_Type()
)
bearerCurrentExtRAIRcvCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentExtRAIRcvCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentExtRAIRcvCnts.setDescription("This object contains the number of external RAI AAL2 (Type 2) received in this bearerEndptNum since its creation. ")
_BearerCurrentConnAISCnts_Type = Counter32
_BearerCurrentConnAISCnts_Object = MibTableColumn
bearerCurrentConnAISCnts = _BearerCurrentConnAISCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 22),
    _BearerCurrentConnAISCnts_Type()
)
bearerCurrentConnAISCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentConnAISCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentConnAISCnts.setDescription("This object contains count of external Connection AIS AAL2 (Type 2) received in this bearerEndptNum since its creation. ")
_BearerCurrentConnRDICnts_Type = Counter32
_BearerCurrentConnRDICnts_Object = MibTableColumn
bearerCurrentConnRDICnts = _BearerCurrentConnRDICnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 23),
    _BearerCurrentConnRDICnts_Type()
)
bearerCurrentConnRDICnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentConnRDICnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentConnRDICnts.setDescription("This object contains the count of external Connection RDI (Remote Defect Indication) AAL2 (Type 2) received in this bearerEndptNum since its creation. ")
_BearerCurrentExtAISXmtCnts_Type = Counter32
_BearerCurrentExtAISXmtCnts_Object = MibTableColumn
bearerCurrentExtAISXmtCnts = _BearerCurrentExtAISXmtCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 24),
    _BearerCurrentExtAISXmtCnts_Type()
)
bearerCurrentExtAISXmtCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentExtAISXmtCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentExtAISXmtCnts.setDescription("This object contains the count of external AIS AAL2 (Type 2) transmitted in this bearerEndptNum since its creation. ")
_BearerCurrentExtRAIXmtCnts_Type = Counter32
_BearerCurrentExtRAIXmtCnts_Object = MibTableColumn
bearerCurrentExtRAIXmtCnts = _BearerCurrentExtRAIXmtCnts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 9, 1, 1, 25),
    _BearerCurrentExtRAIXmtCnts_Type()
)
bearerCurrentExtRAIXmtCnts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bearerCurrentExtRAIXmtCnts.setStatus("current")
if mibBuilder.loadTexts:
    bearerCurrentExtRAIXmtCnts.setDescription("This object contains the count of external RAI AAL2 (Type 2) transmitted in this bearerEndptNum since its creation. ")
_CvismAtmTrunkMIBConformance_ObjectIdentity = ObjectIdentity
cvismAtmTrunkMIBConformance = _CvismAtmTrunkMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2)
)
_CvismAtmTrunkMIBGroups_ObjectIdentity = ObjectIdentity
cvismAtmTrunkMIBGroups = _CvismAtmTrunkMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 1)
)
_CvismAtmTrunkMIBCompliances_ObjectIdentity = ObjectIdentity
cvismAtmTrunkMIBCompliances = _CvismAtmTrunkMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 2)
)

# Managed Objects groups

ciscoVismBearerConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 1, 1)
)
ciscoVismBearerConnGroup.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "bearerEndptNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCid"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLcn"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerSentPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerRcvdPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerSentOctets"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerRcvdOctets"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLostPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerJitter"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLatency"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ExtAISCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ExtRAICnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ConnAISCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ConnRDICnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCntClrButton"))
)
if mibBuilder.loadTexts:
    ciscoVismBearerConnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismBearerConnGroup.setDescription("The collection of objects which are used to represent VISM Bearer connection.")

ciscoVismAAl2CidGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 1, 2)
)
ciscoVismAAl2CidGroup.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidLcn"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2EndptNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidRowStatus"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidType3Redundancy"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidVad"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidProfileType"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidProfileNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidCodecType"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidDtmfTransport"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidCasTransport"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidEcanEnable"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2InitVadTimer"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CnfPktPeriod"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidICSEnable"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidState"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidFailReason"))
)
if mibBuilder.loadTexts:
    ciscoVismAAl2CidGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismAAl2CidGroup.setDescription("The collection of objects which are used to represent VISM AAL2 CID connection.")

ciscoVismAAl2CidGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 1, 3)
)
ciscoVismAAl2CidGroupRev1.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidLcn"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2EndptNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidRowStatus"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidType3Redundancy"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidVad"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidProfileType"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidProfileNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidCodecType"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidDtmfTransport"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidCasTransport"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidEcanEnable"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2InitVadTimer"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CnfPktPeriod"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidICSEnable"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidState"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidFailReason"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "vismAal2CidAdminState"))
)
if mibBuilder.loadTexts:
    ciscoVismAAl2CidGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismAAl2CidGroupRev1.setDescription("The collection of objects which are used to represent VISM AAL2 CID connection.")

ciscoVismBearerConnGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 1, 4)
)
ciscoVismBearerConnGroupRev1.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "bearerEndptNum"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCid"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLcn"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerSentPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerRcvdPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerSentOctets"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerRcvdOctets"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLostPkts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerJitter"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerLatency"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ExtAISCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ExtRAICnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ConnAISCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerAal2ConnRDICnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCntClrButton"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerPeakXmtCellRate"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentXmtCellRate"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerPeakRcvCellRate"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentRcvCellRate"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentExtAISRcvCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentExtRAIRcvCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentConnAISCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentConnRDICnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentExtAISXmtCnts"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "bearerCurrentExtRAIXmtCnts"))
)
if mibBuilder.loadTexts:
    ciscoVismBearerConnGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismBearerConnGroupRev1.setDescription("The collection of objects which are used to represent VISM Bearer connection.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvismAtmTrunkCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 2, 1)
)
cvismAtmTrunkCompliance.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismBearerConnGroup"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismAAl2CidGroup"))
)
if mibBuilder.loadTexts:
    cvismAtmTrunkCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvismAtmTrunkCompliance.setDescription("The compliance statement for objects related to VISM Bearer and CID Connection.")

cvismAtmTrunkComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 2, 2)
)
cvismAtmTrunkComplianceRev1.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismBearerConnGroup"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismAAl2CidGroupRev1"))
)
if mibBuilder.loadTexts:
    cvismAtmTrunkComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvismAtmTrunkComplianceRev1.setDescription("The compliance statement for objects related to VISM Bearer and CID Connection.")

cvismAtmTrunkComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 87, 2, 2, 3)
)
cvismAtmTrunkComplianceRev2.setObjects(
      *(("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismBearerConnGroupRev1"),
        ("CISCO-VISM-ATM-TRUNK-MIB", "ciscoVismAAl2CidGroupRev1"))
)
if mibBuilder.loadTexts:
    cvismAtmTrunkComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvismAtmTrunkComplianceRev2.setDescription("The compliance statement for objects related to VISM Bearer and CID Connection.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-ATM-TRUNK-MIB",
    **{"vismAal2CidGrp": vismAal2CidGrp,
       "vismAal2CidCnfTable": vismAal2CidCnfTable,
       "vismAal2CidEntry": vismAal2CidEntry,
       "vismAal2CidNum": vismAal2CidNum,
       "vismAal2CidLcn": vismAal2CidLcn,
       "vismAal2EndptNum": vismAal2EndptNum,
       "vismAal2CidRowStatus": vismAal2CidRowStatus,
       "vismAal2CidType3Redundancy": vismAal2CidType3Redundancy,
       "vismAal2CidVad": vismAal2CidVad,
       "vismAal2CidProfileType": vismAal2CidProfileType,
       "vismAal2CidProfileNum": vismAal2CidProfileNum,
       "vismAal2CidCodecType": vismAal2CidCodecType,
       "vismAal2CidDtmfTransport": vismAal2CidDtmfTransport,
       "vismAal2CidCasTransport": vismAal2CidCasTransport,
       "vismAal2CidEcanEnable": vismAal2CidEcanEnable,
       "vismAal2InitVadTimer": vismAal2InitVadTimer,
       "vismAal2CnfPktPeriod": vismAal2CnfPktPeriod,
       "vismAal2CidICSEnable": vismAal2CidICSEnable,
       "vismAal2CidState": vismAal2CidState,
       "vismAal2CidFailReason": vismAal2CidFailReason,
       "vismAal2CidAdminState": vismAal2CidAdminState,
       "bearerConnGrp": bearerConnGrp,
       "bearerConnTable": bearerConnTable,
       "bearerConnEntry": bearerConnEntry,
       "bearerEndptNum": bearerEndptNum,
       "bearerCid": bearerCid,
       "bearerLcn": bearerLcn,
       "bearerSentPkts": bearerSentPkts,
       "bearerRcvdPkts": bearerRcvdPkts,
       "bearerSentOctets": bearerSentOctets,
       "bearerRcvdOctets": bearerRcvdOctets,
       "bearerLostPkts": bearerLostPkts,
       "bearerJitter": bearerJitter,
       "bearerLatency": bearerLatency,
       "bearerAal2ExtAISCnts": bearerAal2ExtAISCnts,
       "bearerAal2ExtRAICnts": bearerAal2ExtRAICnts,
       "bearerAal2ConnAISCnts": bearerAal2ConnAISCnts,
       "bearerAal2ConnRDICnts": bearerAal2ConnRDICnts,
       "bearerCntClrButton": bearerCntClrButton,
       "bearerPeakXmtCellRate": bearerPeakXmtCellRate,
       "bearerCurrentXmtCellRate": bearerCurrentXmtCellRate,
       "bearerPeakRcvCellRate": bearerPeakRcvCellRate,
       "bearerCurrentRcvCellRate": bearerCurrentRcvCellRate,
       "bearerCurrentExtAISRcvCnts": bearerCurrentExtAISRcvCnts,
       "bearerCurrentExtRAIRcvCnts": bearerCurrentExtRAIRcvCnts,
       "bearerCurrentConnAISCnts": bearerCurrentConnAISCnts,
       "bearerCurrentConnRDICnts": bearerCurrentConnRDICnts,
       "bearerCurrentExtAISXmtCnts": bearerCurrentExtAISXmtCnts,
       "bearerCurrentExtRAIXmtCnts": bearerCurrentExtRAIXmtCnts,
       "ciscoVismAtmTrunkMIB": ciscoVismAtmTrunkMIB,
       "cvismAtmTrunkMIBConformance": cvismAtmTrunkMIBConformance,
       "cvismAtmTrunkMIBGroups": cvismAtmTrunkMIBGroups,
       "ciscoVismBearerConnGroup": ciscoVismBearerConnGroup,
       "ciscoVismAAl2CidGroup": ciscoVismAAl2CidGroup,
       "ciscoVismAAl2CidGroupRev1": ciscoVismAAl2CidGroupRev1,
       "ciscoVismBearerConnGroupRev1": ciscoVismBearerConnGroupRev1,
       "cvismAtmTrunkMIBCompliances": cvismAtmTrunkMIBCompliances,
       "cvismAtmTrunkCompliance": cvismAtmTrunkCompliance,
       "cvismAtmTrunkComplianceRev1": cvismAtmTrunkComplianceRev1,
       "cvismAtmTrunkComplianceRev2": cvismAtmTrunkComplianceRev2}
)
