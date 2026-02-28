# SNMP MIB module (CISCO-WAN-FR-SIGNALING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-FR-SIGNALING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:35 2026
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

(frPortCnfSig,
 frPortCntSig) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "frPortCnfSig",
    "frPortCntSig")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanFrSignalingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 46)
)
if mibBuilder.loadTexts:
    ciscoWanFrSignalingMIB.setRevisions(
        ("2003-03-24 00:00",
         "2002-09-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanFrSignalingMIB.setLastUpdated("200303240000Z")
if mibBuilder.loadTexts:
    ciscoWanFrSignalingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanFrSignalingMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanFrSignalingMIB.setDescription("The MIB module to configure LMI and CLLM on a frame relay ports. This mib module also contains objects to represent LMI and CLLM statistics information. The frame relay logical port is referred to as 'frame relay port' in this mib. The 'logical port' refers to frame relay port. LMI : Local Management Interface. The Frame Relay LMI is a set of enhancements to the basic Frame Relay Specification. The Key Frame Relay LMI extensions include global addressing, virtual circuit status messages and multicasting. The LMI includes support for a keepalive mechanism, which verifies that data is flowing, and a status mechanism, which provides an on-going status report on the DLCIs known to the switch. The LMI Global Addressing extension gives Frame Relay DLCI values global rather than local significance. The global addressing extension adds functionality and manageability to Frame Relay internetworks. The LMI virtual circuit messages provide communication and synchronization between Frame Relay DTE and DCE devices. These messages are periodically report on the status of PVCs, which prevents data from being sent into black holes(that, over PVCs that no longer exist). LMI UNI signaling enables subscribers to find out about the PVC status of the network, thus inhibiting the use of an unavailable PVC and supplies procedures for detecting and modifying following events: * deletion of a PVC * addition of a PVC * availability of a configured PVC * unavailability of a configured PVC * error due to LMI message sequencing ELMI : Enhanced LMI ELMI allows the router to learn QoS(Quality of Service) parameters from the switch and use them for traffic shaping, configuration or management purposes. CLLM : Consolidated Link Layer Management. The CLLM is an out-of-band mechanism to transport congestion-related information to the far end. The CLLM enables the Frame Relay network to more efficiently relay congestion notifications to the DTE(router). The CLLM congestion notification is sent on the reserved data link connection identifier(DLCI) 1023. Frame Forwarding Port: Frame Forwarding Ports are identified by portType = frame-forward(3). The signaling parameters are not applicable to these ports.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_FrPortCnfSigLMIGrp_ObjectIdentity = ObjectIdentity
frPortCnfSigLMIGrp = _FrPortCnfSigLMIGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1)
)
_FrPortCnfSigLMIGrpTable_Object = MibTable
frPortCnfSigLMIGrpTable = _FrPortCnfSigLMIGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    frPortCnfSigLMIGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfSigLMIGrpTable.setDescription("This table is for configuration of singaling(LMI) on frame relay ports.")
_FrPortCnfSigLMIGrpEntry_Object = MibTableRow
frPortCnfSigLMIGrpEntry = _FrPortCnfSigLMIGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1)
)
frPortCnfSigLMIGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-SIGNALING-MIB", "lmiCnfPortNum"),
)
if mibBuilder.loadTexts:
    frPortCnfSigLMIGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfSigLMIGrpEntry.setDescription("An entry for each frame relay port. The entries are applicable only for following ports: portType = frame-relay(1), portType = frFUNI(2). This table is not applicable for Frame Forwarding ports,i.e portType = frame-forward(3).")


class _LmiCnfPortNum_Type(Integer32):
    """Custom type lmiCnfPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_LmiCnfPortNum_Type.__name__ = "Integer32"
_LmiCnfPortNum_Object = MibTableColumn
lmiCnfPortNum = _LmiCnfPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 1),
    _LmiCnfPortNum_Type()
)
lmiCnfPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lmiCnfPortNum.setStatus("current")
if mibBuilder.loadTexts:
    lmiCnfPortNum.setReference("portNum object in CISCO-WAN-FR-PORT-MIB.my")
if mibBuilder.loadTexts:
    lmiCnfPortNum.setDescription("The value of this object identifies the frame relay port. The value of this object must be same as the value of 'portNum' from frPortCnfPortGrpTable. The Frame Forwarding Port value is not valid for this object.")


class _SignallingProtocolType_Type(Integer32):
    """Custom type signallingProtocolType based on Integer32"""
    defaultValue = 2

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
        *(("other", 1),
          ("noSignalling", 2),
          ("strataLMI", 3),
          ("annexAUNI", 4),
          ("annexDUNI", 5),
          ("annexANNI", 6),
          ("annexDNNI", 7))
    )


_SignallingProtocolType_Type.__name__ = "Integer32"
_SignallingProtocolType_Object = MibTableColumn
signallingProtocolType = _SignallingProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 2),
    _SignallingProtocolType_Type()
)
signallingProtocolType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    signallingProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    signallingProtocolType.setReference("ANSI T1.617 Annex D, ITU Q.933 Annex A.")
if mibBuilder.loadTexts:
    signallingProtocolType.setDescription("The value of this object is used for configuring the LMI signaling protocol type. 1 - other. Not a valid value for SET request. 2 - noSignalling 3 - strataLMI 4 - annexAUNI 5 - annexDUNI 6 - annexANNI 7 - annexDNNI The ports with portType = frame-forward(3) can be set to noSingalling(2) only. The value strataLMI(3) is not supported for portHeaderLen = fourOctets(2).")


class _AsynchronousUpdates_Type(Integer32):
    """Custom type asynchronousUpdates based on Integer32"""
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
        *(("disable", 1),
          ("enable", 2),
          ("fsenable", 3),
          ("updfsenable", 4))
    )


_AsynchronousUpdates_Type.__name__ = "Integer32"
_AsynchronousUpdates_Object = MibTableColumn
asynchronousUpdates = _AsynchronousUpdates_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 3),
    _AsynchronousUpdates_Type()
)
asynchronousUpdates.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    asynchronousUpdates.setStatus("current")
if mibBuilder.loadTexts:
    asynchronousUpdates.setDescription("This object is used for configuring asynchronous updates. The possible values are : disable(1) : disable Asynchronous Status Updates & Unsolicited Full Status enable(2) : enable Asynchronous Status Updates fsenable(3) : enable Unsolicited Full Status updfsenable(4) : enable Asynchronous Status Updates & Unsolicited Full Status.")


class _T391LinkIntegrityTimer_Type(Integer32):
    """Custom type t391LinkIntegrityTimer based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 30),
    )


_T391LinkIntegrityTimer_Type.__name__ = "Integer32"
_T391LinkIntegrityTimer_Object = MibTableColumn
t391LinkIntegrityTimer = _T391LinkIntegrityTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 4),
    _T391LinkIntegrityTimer_Type()
)
t391LinkIntegrityTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t391LinkIntegrityTimer.setStatus("current")
if mibBuilder.loadTexts:
    t391LinkIntegrityTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    t391LinkIntegrityTimer.setDescription("The value of this object identifies the desired User-side T391 link integrity verification polling timer value for this UNI/NNI logical port.")


class _T392PollingVerificationTimer_Type(Integer32):
    """Custom type t392PollingVerificationTimer based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 30),
    )


_T392PollingVerificationTimer_Type.__name__ = "Integer32"
_T392PollingVerificationTimer_Object = MibTableColumn
t392PollingVerificationTimer = _T392PollingVerificationTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 5),
    _T392PollingVerificationTimer_Type()
)
t392PollingVerificationTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    t392PollingVerificationTimer.setStatus("current")
if mibBuilder.loadTexts:
    t392PollingVerificationTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    t392PollingVerificationTimer.setDescription("The value of this object identifies the desired Network-side T392 polling verification timer value (nT2 for LMI) for this UNI/NNI logical port. This is the length of time the network should wait between Status Inquiry Messages.")


class _N391FullStatusPollingCounter_Type(Integer32):
    """Custom type n391FullStatusPollingCounter based on Integer32"""
    defaultValue = 6

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_N391FullStatusPollingCounter_Type.__name__ = "Integer32"
_N391FullStatusPollingCounter_Object = MibTableColumn
n391FullStatusPollingCounter = _N391FullStatusPollingCounter_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 6),
    _N391FullStatusPollingCounter_Type()
)
n391FullStatusPollingCounter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    n391FullStatusPollingCounter.setStatus("current")
if mibBuilder.loadTexts:
    n391FullStatusPollingCounter.setUnits("Polls")
if mibBuilder.loadTexts:
    n391FullStatusPollingCounter.setReference("Q.933 Annex A [22], T1.617 Annex D [17]")
if mibBuilder.loadTexts:
    n391FullStatusPollingCounter.setDescription("The value of this object identifies the User-Side 391 full status polling cycle value for this UNI/NNI logical port.")


class _N392ErrorThreshold_Type(Integer32):
    """Custom type n392ErrorThreshold based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_N392ErrorThreshold_Type.__name__ = "Integer32"
_N392ErrorThreshold_Object = MibTableColumn
n392ErrorThreshold = _N392ErrorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 7),
    _N392ErrorThreshold_Type()
)
n392ErrorThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    n392ErrorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    n392ErrorThreshold.setReference("Q.933 Annex A [22], T1.617 Annex D [17]")
if mibBuilder.loadTexts:
    n392ErrorThreshold.setDescription("The value of this object identifies the desired User-side/Network-side N392 error threshold value for this UNI/NNI logical port.")


class _N393MonitoredEventCount_Type(Integer32):
    """Custom type n393MonitoredEventCount based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_N393MonitoredEventCount_Type.__name__ = "Integer32"
_N393MonitoredEventCount_Object = MibTableColumn
n393MonitoredEventCount = _N393MonitoredEventCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 8),
    _N393MonitoredEventCount_Type()
)
n393MonitoredEventCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    n393MonitoredEventCount.setStatus("current")
if mibBuilder.loadTexts:
    n393MonitoredEventCount.setUnits("Events")
if mibBuilder.loadTexts:
    n393MonitoredEventCount.setReference("Q.933 Annex A [22], T1.617 Annex D [17]")
if mibBuilder.loadTexts:
    n393MonitoredEventCount.setDescription("The value of this object identifies the desired User-side/Network-side N393 monitored events count value for this UNI/NNI logical port.")


class _EnhancedLmi_Type(Integer32):
    """Custom type enhancedLmi based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_EnhancedLmi_Type.__name__ = "Integer32"
_EnhancedLmi_Object = MibTableColumn
enhancedLmi = _EnhancedLmi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 9),
    _EnhancedLmi_Type()
)
enhancedLmi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    enhancedLmi.setStatus("current")
if mibBuilder.loadTexts:
    enhancedLmi.setDescription("This object enables/disables the Enhanced LMI (ELMI) on the frame relay port.")


class _PortFRF1Dot2Support_Type(Integer32):
    """Custom type portFRF1Dot2Support based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_PortFRF1Dot2Support_Type.__name__ = "Integer32"
_PortFRF1Dot2Support_Object = MibTableColumn
portFRF1Dot2Support = _PortFRF1Dot2Support_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 10),
    _PortFRF1Dot2Support_Type()
)
portFRF1Dot2Support.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portFRF1Dot2Support.setStatus("current")
if mibBuilder.loadTexts:
    portFRF1Dot2Support.setReference("FRF 1.2")
if mibBuilder.loadTexts:
    portFRF1Dot2Support.setDescription("This object enables/disables the FRF 1.2 feature. This object is added for FRSM12. This object is not applicable to MGX Release 1.x ")


class _PortLmiSigConfMethod_Type(Integer32):
    """Custom type portLmiSigConfMethod based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("autosense", 2))
    )


_PortLmiSigConfMethod_Type.__name__ = "Integer32"
_PortLmiSigConfMethod_Object = MibTableColumn
portLmiSigConfMethod = _PortLmiSigConfMethod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 1, 1, 1, 11),
    _PortLmiSigConfMethod_Type()
)
portLmiSigConfMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portLmiSigConfMethod.setStatus("current")
if mibBuilder.loadTexts:
    portLmiSigConfMethod.setDescription(" This object enables/disables the port LMI signalling autosense. Setting this object to autosense(2) enables the port to autodetect and configure port LMI signalling type. signallingProtocolType mib should be set to noSignalling while this object is being set to autosense(2). If signallingProtocolType mib is set to a value other than noSignalling while this object is being set to autosense(2), the set request fails. When this object is set to manual(1), user needs to manually configure the port LMI signalling type using the signallingProtocolType mib. signallingProtocolType can be configured to any valid value including noSignalling when this object is set to manual(1). ")
_FrPortCnfSigCLLMGrp_ObjectIdentity = ObjectIdentity
frPortCnfSigCLLMGrp = _FrPortCnfSigCLLMGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2)
)
_FrPortCnfSigCLLMGrpTable_Object = MibTable
frPortCnfSigCLLMGrpTable = _FrPortCnfSigCLLMGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    frPortCnfSigCLLMGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfSigCLLMGrpTable.setDescription("This table is configuring the CLLM on frame relay ports. This table is not applicable for Frame Forwarding ports.")
_FrPortCnfSigCLLMGrpEntry_Object = MibTableRow
frPortCnfSigCLLMGrpEntry = _FrPortCnfSigCLLMGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1, 1)
)
frPortCnfSigCLLMGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-SIGNALING-MIB", "cllmCnfPortNum"),
)
if mibBuilder.loadTexts:
    frPortCnfSigCLLMGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfSigCLLMGrpEntry.setDescription("An entry for each frame relay port. The entries are applicable only for following ports: portType = frame-relay(1), portType = frFUNI(2). This table is not applicable for Frame Forwarding ports,i.e portType = frame-forward(3).")


class _CllmCnfPortNum_Type(Integer32):
    """Custom type cllmCnfPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CllmCnfPortNum_Type.__name__ = "Integer32"
_CllmCnfPortNum_Object = MibTableColumn
cllmCnfPortNum = _CllmCnfPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1, 1, 1),
    _CllmCnfPortNum_Type()
)
cllmCnfPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cllmCnfPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cllmCnfPortNum.setReference("portNum object in CISCO-WAN-FR-PORT-MIB.my")
if mibBuilder.loadTexts:
    cllmCnfPortNum.setDescription("The value of this object identifies the frame relay port. The value of this object must be same as the value of 'portNum' from frPortCnfPortGrpTable. The Frame Forwarding Port value is not valid for this object.")


class _CllmEnable_Type(Integer32):
    """Custom type cllmEnable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_CllmEnable_Type.__name__ = "Integer32"
_CllmEnable_Object = MibTableColumn
cllmEnable = _CllmEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1, 1, 2),
    _CllmEnable_Type()
)
cllmEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cllmEnable.setStatus("current")
if mibBuilder.loadTexts:
    cllmEnable.setDescription("This object is used for enabling/disabling CLLM on frame relay port. When set to 'disabled', CLLM is disabled. When set to 'enabled', CLLM is enabled.")


class _XmtCLLMStatusTimer_Type(Integer32):
    """Custom type xmtCLLMStatusTimer based on Integer32"""
    defaultValue = 40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(40, 5000),
    )


_XmtCLLMStatusTimer_Type.__name__ = "Integer32"
_XmtCLLMStatusTimer_Object = MibTableColumn
xmtCLLMStatusTimer = _XmtCLLMStatusTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1, 1, 3),
    _XmtCLLMStatusTimer_Type()
)
xmtCLLMStatusTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    xmtCLLMStatusTimer.setStatus("current")
if mibBuilder.loadTexts:
    xmtCLLMStatusTimer.setUnits("milli-seconds")
if mibBuilder.loadTexts:
    xmtCLLMStatusTimer.setDescription("Interval in milliseconds for CLLM to send CLLM updates.")


class _RcvCLLMStatusTimer_Type(Integer32):
    """Custom type rcvCLLMStatusTimer based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1000
        )
    )
    namedValues = NamedValues(
        ("rcvCLLMTimerValue", 1000)
    )


_RcvCLLMStatusTimer_Type.__name__ = "Integer32"
_RcvCLLMStatusTimer_Object = MibTableColumn
rcvCLLMStatusTimer = _RcvCLLMStatusTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 2, 2, 1, 1, 4),
    _RcvCLLMStatusTimer_Type()
)
rcvCLLMStatusTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvCLLMStatusTimer.setStatus("current")
if mibBuilder.loadTexts:
    rcvCLLMStatusTimer.setDescription("Timeout value for receiving CLLM updates.")
_FrPortCntSigLMIGrp_ObjectIdentity = ObjectIdentity
frPortCntSigLMIGrp = _FrPortCntSigLMIGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1)
)
_FrPortCntSigLMIGrpTable_Object = MibTable
frPortCntSigLMIGrpTable = _FrPortCntSigLMIGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1)
)
if mibBuilder.loadTexts:
    frPortCntSigLMIGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntSigLMIGrpTable.setDescription("This table contains the LMI statistics of frame relay ports.")
_FrPortCntSigLMIGrpEntry_Object = MibTableRow
frPortCntSigLMIGrpEntry = _FrPortCntSigLMIGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1)
)
frPortCntSigLMIGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-SIGNALING-MIB", "lmiSigPortNum"),
)
if mibBuilder.loadTexts:
    frPortCntSigLMIGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntSigLMIGrpEntry.setDescription("An entry for each frame relay port. Each entry identifies the LMI statistics supported on a frame relay port. The entries are applicable only for following ports: portType = frame-relay(1), portType = frFUNI(2). This table is not applicable for Frame Forwarding ports,i.e portType = frame-forward(3).")


class _LmiSigPortNum_Type(Integer32):
    """Custom type lmiSigPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_LmiSigPortNum_Type.__name__ = "Integer32"
_LmiSigPortNum_Object = MibTableColumn
lmiSigPortNum = _LmiSigPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 1),
    _LmiSigPortNum_Type()
)
lmiSigPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lmiSigPortNum.setStatus("current")
if mibBuilder.loadTexts:
    lmiSigPortNum.setReference("portNum object in CISCO-WAN-FR-PORT-MIB.my")
if mibBuilder.loadTexts:
    lmiSigPortNum.setDescription("The value of this object refers to the frame relay port. The value for this object must be same as the 'portNum' object defined in frPortCnfPortGrpTable. The frame forwarding port value is not valid for this object.")
_RcvStatusInquiry_Type = Counter32
_RcvStatusInquiry_Object = MibTableColumn
rcvStatusInquiry = _RcvStatusInquiry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 2),
    _RcvStatusInquiry_Type()
)
rcvStatusInquiry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvStatusInquiry.setStatus("current")
if mibBuilder.loadTexts:
    rcvStatusInquiry.setDescription("The number of Status Inquiry messages received.")
_RcvInvalidRequest_Type = Counter32
_RcvInvalidRequest_Object = MibTableColumn
rcvInvalidRequest = _RcvInvalidRequest_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 3),
    _RcvInvalidRequest_Type()
)
rcvInvalidRequest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvInvalidRequest.setStatus("current")
if mibBuilder.loadTexts:
    rcvInvalidRequest.setDescription("The number of Invalid Request messages received.")
_RcvUNISeqMismatch_Type = Counter32
_RcvUNISeqMismatch_Object = MibTableColumn
rcvUNISeqMismatch = _RcvUNISeqMismatch_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 4),
    _RcvUNISeqMismatch_Type()
)
rcvUNISeqMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvUNISeqMismatch.setStatus("current")
if mibBuilder.loadTexts:
    rcvUNISeqMismatch.setDescription("The number of times UNI messages with sequence number mismatches were received.")
_XmtStatus_Type = Counter32
_XmtStatus_Object = MibTableColumn
xmtStatus = _XmtStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 5),
    _XmtStatus_Type()
)
xmtStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtStatus.setStatus("current")
if mibBuilder.loadTexts:
    xmtStatus.setDescription("The number of times Status response messages transmitted.")
_XmtAsynchUpdate_Type = Counter32
_XmtAsynchUpdate_Object = MibTableColumn
xmtAsynchUpdate = _XmtAsynchUpdate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 6),
    _XmtAsynchUpdate_Type()
)
xmtAsynchUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtAsynchUpdate.setStatus("current")
if mibBuilder.loadTexts:
    xmtAsynchUpdate.setDescription("The number of times Asynch Status messages transmitted.")
_UniSignalingTimeout_Type = Counter32
_UniSignalingTimeout_Object = MibTableColumn
uniSignalingTimeout = _UniSignalingTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 7),
    _UniSignalingTimeout_Type()
)
uniSignalingTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    uniSignalingTimeout.setStatus("current")
if mibBuilder.loadTexts:
    uniSignalingTimeout.setDescription("The number of times UNI Status requests were not received.")
_XmtStatusInquiry_Type = Counter32
_XmtStatusInquiry_Object = MibTableColumn
xmtStatusInquiry = _XmtStatusInquiry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 8),
    _XmtStatusInquiry_Type()
)
xmtStatusInquiry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtStatusInquiry.setStatus("current")
if mibBuilder.loadTexts:
    xmtStatusInquiry.setDescription("The number of Status Inquiry messages transmitted.")
_RcvStatus_Type = Counter32
_RcvStatus_Object = MibTableColumn
rcvStatus = _RcvStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 9),
    _RcvStatus_Type()
)
rcvStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvStatus.setStatus("current")
if mibBuilder.loadTexts:
    rcvStatus.setDescription("The number of times Status response messages received.")
_RcvAsynchUpdate_Type = Counter32
_RcvAsynchUpdate_Object = MibTableColumn
rcvAsynchUpdate = _RcvAsynchUpdate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 10),
    _RcvAsynchUpdate_Type()
)
rcvAsynchUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvAsynchUpdate.setStatus("current")
if mibBuilder.loadTexts:
    rcvAsynchUpdate.setDescription("The number of times Asynch Status messages received ")
_RcvNNISeqMismatch_Type = Counter32
_RcvNNISeqMismatch_Object = MibTableColumn
rcvNNISeqMismatch = _RcvNNISeqMismatch_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 11),
    _RcvNNISeqMismatch_Type()
)
rcvNNISeqMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvNNISeqMismatch.setStatus("current")
if mibBuilder.loadTexts:
    rcvNNISeqMismatch.setDescription("The number of times NNI messages with sequence number mismatches were received.")
_NniSignalingTimeout_Type = Counter32
_NniSignalingTimeout_Object = MibTableColumn
nniSignalingTimeout = _NniSignalingTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 1, 1, 1, 12),
    _NniSignalingTimeout_Type()
)
nniSignalingTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nniSignalingTimeout.setStatus("current")
if mibBuilder.loadTexts:
    nniSignalingTimeout.setDescription("The number of times NNI Status requests were not received.")
_FrPortCntSigCLLMGrp_ObjectIdentity = ObjectIdentity
frPortCntSigCLLMGrp = _FrPortCntSigCLLMGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2)
)
_FrPortCntSigCLLMGrpTable_Object = MibTable
frPortCntSigCLLMGrpTable = _FrPortCntSigCLLMGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1)
)
if mibBuilder.loadTexts:
    frPortCntSigCLLMGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntSigCLLMGrpTable.setDescription("This table is for CLLM statistics for frame relay ports.")
_FrPortCntSigCLLMGrpEntry_Object = MibTableRow
frPortCntSigCLLMGrpEntry = _FrPortCntSigCLLMGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1)
)
frPortCntSigCLLMGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-SIGNALING-MIB", "cllmSigPortNum"),
)
if mibBuilder.loadTexts:
    frPortCntSigCLLMGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntSigCLLMGrpEntry.setDescription(" An entry for frame relay port. The entries are applicable only for following ports: portType = frame-relay(1), portType = frFUNI(2). This table is not applicable for Frame Forwarding ports,i.e portType = frame-forward(3).")


class _CllmSigPortNum_Type(Integer32):
    """Custom type cllmSigPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CllmSigPortNum_Type.__name__ = "Integer32"
_CllmSigPortNum_Object = MibTableColumn
cllmSigPortNum = _CllmSigPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 1),
    _CllmSigPortNum_Type()
)
cllmSigPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cllmSigPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cllmSigPortNum.setReference("portNum object in CISCO-WAN-FR-PORT-MIB.my")
if mibBuilder.loadTexts:
    cllmSigPortNum.setDescription("The value of this object identifies the frame relay port. The value of this object must be same as the value of 'portNum' from frPortCnfPortGrpTable. The Frame Forwarding Port value is not valid for this object.")
_RcvFramesCLLM_Type = Counter32
_RcvFramesCLLM_Object = MibTableColumn
rcvFramesCLLM = _RcvFramesCLLM_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 2),
    _RcvFramesCLLM_Type()
)
rcvFramesCLLM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesCLLM.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesCLLM.setUnits("frames")
if mibBuilder.loadTexts:
    rcvFramesCLLM.setDescription("The number of CLLM frames received.")
_RcvBytesCLLM_Type = Counter32
_RcvBytesCLLM_Object = MibTableColumn
rcvBytesCLLM = _RcvBytesCLLM_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 3),
    _RcvBytesCLLM_Type()
)
rcvBytesCLLM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvBytesCLLM.setStatus("current")
if mibBuilder.loadTexts:
    rcvBytesCLLM.setUnits("bytes")
if mibBuilder.loadTexts:
    rcvBytesCLLM.setDescription("The number of CLLM bytes received.")
_XmtFramesCLLM_Type = Counter32
_XmtFramesCLLM_Object = MibTableColumn
xmtFramesCLLM = _XmtFramesCLLM_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 4),
    _XmtFramesCLLM_Type()
)
xmtFramesCLLM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtFramesCLLM.setStatus("current")
if mibBuilder.loadTexts:
    xmtFramesCLLM.setUnits("frames")
if mibBuilder.loadTexts:
    xmtFramesCLLM.setDescription("The number of CLLM frames transmitted.")
_XmtBytesCLLM_Type = Counter32
_XmtBytesCLLM_Object = MibTableColumn
xmtBytesCLLM = _XmtBytesCLLM_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 5),
    _XmtBytesCLLM_Type()
)
xmtBytesCLLM.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtBytesCLLM.setStatus("current")
if mibBuilder.loadTexts:
    xmtBytesCLLM.setUnits("bytes")
if mibBuilder.loadTexts:
    xmtBytesCLLM.setDescription("The number of CLLM bytes transmitted.")
_CllmFailures_Type = Counter32
_CllmFailures_Object = MibTableColumn
cllmFailures = _CllmFailures_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 2, 2, 1, 1, 6),
    _CllmFailures_Type()
)
cllmFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cllmFailures.setStatus("current")
if mibBuilder.loadTexts:
    cllmFailures.setDescription("The number of times an expected CLLM message was not received.")
_CwfSignalingMIBConformance_ObjectIdentity = ObjectIdentity
cwfSignalingMIBConformance = _CwfSignalingMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2)
)
_CwfSignalingMIBGroups_ObjectIdentity = ObjectIdentity
cwfSignalingMIBGroups = _CwfSignalingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 1)
)
_CwfSignalingMIBCompliances_ObjectIdentity = ObjectIdentity
cwfSignalingMIBCompliances = _CwfSignalingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 2)
)

# Managed Objects groups

ciscoWanFrLmiConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 1, 1)
)
ciscoWanFrLmiConfigGroup.setObjects(
      *(("CISCO-WAN-FR-SIGNALING-MIB", "lmiCnfPortNum"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "signallingProtocolType"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "asynchronousUpdates"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "t391LinkIntegrityTimer"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "t392PollingVerificationTimer"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "n391FullStatusPollingCounter"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "n392ErrorThreshold"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "n393MonitoredEventCount"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "enhancedLmi"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "portFRF1Dot2Support"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "portLmiSigConfMethod"))
)
if mibBuilder.loadTexts:
    ciscoWanFrLmiConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrLmiConfigGroup.setDescription("A collection of objects providing information applicable to Frame Relay Logical Ports (Frame Relay Ports).")

ciscoWanFrLmiStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 1, 2)
)
ciscoWanFrLmiStatsGroup.setObjects(
      *(("CISCO-WAN-FR-SIGNALING-MIB", "lmiSigPortNum"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvStatusInquiry"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvInvalidRequest"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvUNISeqMismatch"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtStatus"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtAsynchUpdate"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "uniSignalingTimeout"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtStatusInquiry"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvStatus"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvAsynchUpdate"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvNNISeqMismatch"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "nniSignalingTimeout"))
)
if mibBuilder.loadTexts:
    ciscoWanFrLmiStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrLmiStatsGroup.setDescription("A collection of objects providing information applicable to LMI statistics on Frame Relay Ports.")

ciscoWanFrCllmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 1, 3)
)
ciscoWanFrCllmGroup.setObjects(
      *(("CISCO-WAN-FR-SIGNALING-MIB", "cllmCnfPortNum"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "cllmEnable"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtCLLMStatusTimer"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvCLLMStatusTimer"))
)
if mibBuilder.loadTexts:
    ciscoWanFrCllmGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrCllmGroup.setDescription("A collection of objects providing information on CLLM applicable to Frame Relay Ports.")

ciscoWanFrCllmStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 1, 4)
)
ciscoWanFrCllmStatsGroup.setObjects(
      *(("CISCO-WAN-FR-SIGNALING-MIB", "cllmSigPortNum"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvFramesCLLM"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "rcvBytesCLLM"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtFramesCLLM"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "xmtBytesCLLM"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "cllmFailures"))
)
if mibBuilder.loadTexts:
    ciscoWanFrCllmStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrCllmStatsGroup.setDescription("A collection of objects providing information applicable to CLLMI statistics on Frame Relay Ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwfSignalingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 46, 2, 2, 1)
)
cwfSignalingMIBCompliance.setObjects(
      *(("CISCO-WAN-FR-SIGNALING-MIB", "ciscoWanFrLmiConfigGroup"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "ciscoWanFrLmiStatsGroup"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "ciscoWanFrCllmGroup"),
        ("CISCO-WAN-FR-SIGNALING-MIB", "ciscoWanFrCllmStatsGroup"))
)
if mibBuilder.loadTexts:
    cwfSignalingMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwfSignalingMIBCompliance.setDescription("The compliance statement for SNMP entities which have network interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-FR-SIGNALING-MIB",
    **{"frPortCnfSigLMIGrp": frPortCnfSigLMIGrp,
       "frPortCnfSigLMIGrpTable": frPortCnfSigLMIGrpTable,
       "frPortCnfSigLMIGrpEntry": frPortCnfSigLMIGrpEntry,
       "lmiCnfPortNum": lmiCnfPortNum,
       "signallingProtocolType": signallingProtocolType,
       "asynchronousUpdates": asynchronousUpdates,
       "t391LinkIntegrityTimer": t391LinkIntegrityTimer,
       "t392PollingVerificationTimer": t392PollingVerificationTimer,
       "n391FullStatusPollingCounter": n391FullStatusPollingCounter,
       "n392ErrorThreshold": n392ErrorThreshold,
       "n393MonitoredEventCount": n393MonitoredEventCount,
       "enhancedLmi": enhancedLmi,
       "portFRF1Dot2Support": portFRF1Dot2Support,
       "portLmiSigConfMethod": portLmiSigConfMethod,
       "frPortCnfSigCLLMGrp": frPortCnfSigCLLMGrp,
       "frPortCnfSigCLLMGrpTable": frPortCnfSigCLLMGrpTable,
       "frPortCnfSigCLLMGrpEntry": frPortCnfSigCLLMGrpEntry,
       "cllmCnfPortNum": cllmCnfPortNum,
       "cllmEnable": cllmEnable,
       "xmtCLLMStatusTimer": xmtCLLMStatusTimer,
       "rcvCLLMStatusTimer": rcvCLLMStatusTimer,
       "frPortCntSigLMIGrp": frPortCntSigLMIGrp,
       "frPortCntSigLMIGrpTable": frPortCntSigLMIGrpTable,
       "frPortCntSigLMIGrpEntry": frPortCntSigLMIGrpEntry,
       "lmiSigPortNum": lmiSigPortNum,
       "rcvStatusInquiry": rcvStatusInquiry,
       "rcvInvalidRequest": rcvInvalidRequest,
       "rcvUNISeqMismatch": rcvUNISeqMismatch,
       "xmtStatus": xmtStatus,
       "xmtAsynchUpdate": xmtAsynchUpdate,
       "uniSignalingTimeout": uniSignalingTimeout,
       "xmtStatusInquiry": xmtStatusInquiry,
       "rcvStatus": rcvStatus,
       "rcvAsynchUpdate": rcvAsynchUpdate,
       "rcvNNISeqMismatch": rcvNNISeqMismatch,
       "nniSignalingTimeout": nniSignalingTimeout,
       "frPortCntSigCLLMGrp": frPortCntSigCLLMGrp,
       "frPortCntSigCLLMGrpTable": frPortCntSigCLLMGrpTable,
       "frPortCntSigCLLMGrpEntry": frPortCntSigCLLMGrpEntry,
       "cllmSigPortNum": cllmSigPortNum,
       "rcvFramesCLLM": rcvFramesCLLM,
       "rcvBytesCLLM": rcvBytesCLLM,
       "xmtFramesCLLM": xmtFramesCLLM,
       "xmtBytesCLLM": xmtBytesCLLM,
       "cllmFailures": cllmFailures,
       "ciscoWanFrSignalingMIB": ciscoWanFrSignalingMIB,
       "cwfSignalingMIBConformance": cwfSignalingMIBConformance,
       "cwfSignalingMIBGroups": cwfSignalingMIBGroups,
       "ciscoWanFrLmiConfigGroup": ciscoWanFrLmiConfigGroup,
       "ciscoWanFrLmiStatsGroup": ciscoWanFrLmiStatsGroup,
       "ciscoWanFrCllmGroup": ciscoWanFrCllmGroup,
       "ciscoWanFrCllmStatsGroup": ciscoWanFrCllmStatsGroup,
       "cwfSignalingMIBCompliances": cwfSignalingMIBCompliances,
       "cwfSignalingMIBCompliance": cwfSignalingMIBCompliance}
)
