# SNMP MIB module (CISCO-DSP-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DSP-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:51 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalName")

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

ciscoDspMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86)
)
if mibBuilder.loadTexts:
    ciscoDspMgmtMIB.setRevisions(
        ("2015-03-16 00:00",
         "2011-02-17 00:00",
         "2009-04-09 00:00",
         "2007-09-03 00:05",
         "2007-06-25 00:00",
         "2007-06-20 00:00",
         "2006-04-14 00:00",
         "2005-11-02 00:00",
         "2005-08-17 00:00",
         "2005-08-04 00:00",
         "2005-06-20 00:00",
         "2005-05-18 00:00",
         "2005-04-18 00:00",
         "2004-10-21 00:00",
         "2003-10-10 00:00",
         "2003-08-20 00:00",
         "2003-08-14 00:00",
         "2000-08-14 00:00",
         "1998-10-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDspMgmtMIB.setLastUpdated("201505120000Z")
if mibBuilder.loadTexts:
    ciscoDspMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDspMgmtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoDspMgmtMIB.setDescription("Digital Signal Processing (DSP) Management MIB module. The MIB module monitors the DSP resource and status. Acronyms & Terms ================ DTMF - Dual Tone Multi-Frequency. DTMF uses two frequencies, the high frequency omponent and the low frequency component, to generate digit signals. DSPFarm - DSPFarm ia a logical name given to a functionality which groups the DSP resources to provide certain service like transcoding and conferencing using DSP. DSPFarm profile - A DSPFarm profile logically groups the DSP to perform service like transcoding and conferencing. It is uniquely identified by a profile number. MTP - Media Termination Point. RTP packet received by MTP in the incoming call leg will be regenerated and send out through the outgoing call leg. transcode - Translating codec. transcoder is used to do codec translation. If incoming call leg negotiates codec-A and outgoing call leg negotiates codec-B then transcoder will convert received RTP packet from codec-A to codec-B or codec-B to codec-A. MTP hardware session - Media termination functionality with using DSP. MTP software session - Media termination functionality without using DSP. RTP - Real-time Transport protocol. Video Pool - A group of DSP resources dedicated to providing video services.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CdspMgmtNotifications_ObjectIdentity = ObjectIdentity
cdspMgmtNotifications = _CdspMgmtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 0)
)
_CdspMgmtObjects_ObjectIdentity = ObjectIdentity
cdspMgmtObjects = _CdspMgmtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1)
)
_CdspCardObjects_ObjectIdentity = ObjectIdentity
cdspCardObjects = _CdspCardObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1)
)
_CdspCardStatusTable_Object = MibTable
cdspCardStatusTable = _CdspCardStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdspCardStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardStatusTable.setDescription("The DSP Card Table. It contains status information of the DSP cards present within the router.")
_CdspCardStatusEntry_Object = MibTableRow
cdspCardStatusEntry = _CdspCardStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1)
)
cdspCardStatusEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cdspCardStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardStatusEntry.setDescription("An entry in the DSP card table indicates the DSP card state, resource utilization. Each entry is created when a DSP software is detected on a DSP card. The entry is deleted when the DSP card is deleted.")
_CdspCardIndex_Type = Integer32
_CdspCardIndex_Object = MibTableColumn
cdspCardIndex = _CdspCardIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 1),
    _CdspCardIndex_Type()
)
cdspCardIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardIndex.setDescription("The object corresponds to cardIndex in the chassis mib. If value of this object is 0, then the entry is not associated to cardIndex of the chassis mib.")


class _CdspCardState_Type(Integer32):
    """Custom type cdspCardState based on Integer32"""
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
        *(("normal", 1),
          ("warning", 2),
          ("critical", 3),
          ("fatal", 4),
          ("offLine", 5))
    )


_CdspCardState_Type.__name__ = "Integer32"
_CdspCardState_Object = MibTableColumn
cdspCardState = _CdspCardState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 2),
    _CdspCardState_Type()
)
cdspCardState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardState.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardState.setDescription("The object indicates the current state of DSP card being monitored. normal - DSP card in normal condition. warning - DSP card has some problem and need attention. critical - DSP card has a major alarm. fatal - DSP card is not functional. DSP subsystem might reset DSP card to recover it from the fatal error condition. After the DSP card is reset successfully, the object cdspCardResourceUtilization and cdspCardLastHiWaterUtilization are reset to 0. If the fatal error is persistent in this object after card is reset, the card should be replaced. offLine - DSP card is in off-line maintenance state.")


class _CdspCardResourceUtilization_Type(Unsigned32):
    """Custom type cdspCardResourceUtilization based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CdspCardResourceUtilization_Type.__name__ = "Unsigned32"
_CdspCardResourceUtilization_Object = MibTableColumn
cdspCardResourceUtilization = _CdspCardResourceUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 3),
    _CdspCardResourceUtilization_Type()
)
cdspCardResourceUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardResourceUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardResourceUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    cdspCardResourceUtilization.setDescription("The object indicates the percentage of current DSP resource utilization of the card. The utilization is a ratio of number of busy DSP resources (for handling calls, transcoding, voice compression,...) to the total available DSP resources.")


class _CdspCardLastHiWaterUtilization_Type(Unsigned32):
    """Custom type cdspCardLastHiWaterUtilization based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CdspCardLastHiWaterUtilization_Type.__name__ = "Unsigned32"
_CdspCardLastHiWaterUtilization_Object = MibTableColumn
cdspCardLastHiWaterUtilization = _CdspCardLastHiWaterUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 4),
    _CdspCardLastHiWaterUtilization_Type()
)
cdspCardLastHiWaterUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardLastHiWaterUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardLastHiWaterUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    cdspCardLastHiWaterUtilization.setDescription("The object indicates the last high water mark of DSP resource utilization. This object is reset to 0 after DSP card is reset.")
_CdspCardLastResetTime_Type = TimeStamp
_CdspCardLastResetTime_Object = MibTableColumn
cdspCardLastResetTime = _CdspCardLastResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 5),
    _CdspCardLastResetTime_Type()
)
cdspCardLastResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardLastResetTime.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardLastResetTime.setDescription("The value of sysUpTime when the last DSP card reset occurred.")
_CdspCardMaxChanPerDSP_Type = Unsigned32
_CdspCardMaxChanPerDSP_Object = MibTableColumn
cdspCardMaxChanPerDSP = _CdspCardMaxChanPerDSP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 6),
    _CdspCardMaxChanPerDSP_Type()
)
cdspCardMaxChanPerDSP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardMaxChanPerDSP.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardMaxChanPerDSP.setUnits("channels")
if mibBuilder.loadTexts:
    cdspCardMaxChanPerDSP.setDescription("The maximum number of channels allowed in each DSP. The value is chosen in an implementation-dependent manner by the DSP functionality. The value of 0 in this object indicates Channelized DSP mode is turned off.")


class _CdspTotalDsp_Type(Unsigned32):
    """Custom type cdspTotalDsp based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CdspTotalDsp_Type.__name__ = "Unsigned32"
_CdspTotalDsp_Object = MibTableColumn
cdspTotalDsp = _CdspTotalDsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 7),
    _CdspTotalDsp_Type()
)
cdspTotalDsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotalDsp.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotalDsp.setDescription("The total number of DSPs in the card.")


class _CdspFailedDsp_Type(Gauge32):
    """Custom type cdspFailedDsp based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CdspFailedDsp_Type.__name__ = "Gauge32"
_CdspFailedDsp_Object = MibTableColumn
cdspFailedDsp = _CdspFailedDsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 8),
    _CdspFailedDsp_Type()
)
cdspFailedDsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspFailedDsp.setStatus("current")
if mibBuilder.loadTexts:
    cdspFailedDsp.setDescription("The number of DSPs in the failed state (i.e cdspOperstate is 'failed')")


class _CdspDspSwitchOverThreshold_Type(Unsigned32):
    """Custom type cdspDspSwitchOverThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CdspDspSwitchOverThreshold_Type.__name__ = "Unsigned32"
_CdspDspSwitchOverThreshold_Object = MibTableColumn
cdspDspSwitchOverThreshold = _CdspDspSwitchOverThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 9),
    _CdspDspSwitchOverThreshold_Type()
)
cdspDspSwitchOverThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspDspSwitchOverThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cdspDspSwitchOverThreshold.setDescription("This object specifies the threshold of DSP failures. When 'cdspFailedDsp' reaches the value of this object, the voice gateway switchover will occur. The maximum value of this object can not be more than the value in 'cdspTotalDsp'")


class _CdspCongestedDsp_Type(Gauge32):
    """Custom type cdspCongestedDsp based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CdspCongestedDsp_Type.__name__ = "Gauge32"
_CdspCongestedDsp_Object = MibTableColumn
cdspCongestedDsp = _CdspCongestedDsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 10),
    _CdspCongestedDsp_Type()
)
cdspCongestedDsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCongestedDsp.setStatus("current")
if mibBuilder.loadTexts:
    cdspCongestedDsp.setDescription("The number of DSPs in the congested state (i.e cdspOperstate is 'congested').")


class _CdspNormalDsp_Type(Gauge32):
    """Custom type cdspNormalDsp based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CdspNormalDsp_Type.__name__ = "Gauge32"
_CdspNormalDsp_Object = MibTableColumn
cdspNormalDsp = _CdspNormalDsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 11),
    _CdspNormalDsp_Type()
)
cdspNormalDsp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspNormalDsp.setStatus("current")
if mibBuilder.loadTexts:
    cdspNormalDsp.setDescription("The number of DSPs in the normal state (i.e cdspOperstate is 'normal').")


class _CdspNx64Dsp_Type(Unsigned32):
    """Custom type cdspNx64Dsp based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CdspNx64Dsp_Type.__name__ = "Unsigned32"
_CdspNx64Dsp_Object = MibTableColumn
cdspNx64Dsp = _CdspNx64Dsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 12),
    _CdspNx64Dsp_Type()
)
cdspNx64Dsp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspNx64Dsp.setStatus("current")
if mibBuilder.loadTexts:
    cdspNx64Dsp.setDescription("This object specifies the number of DSPs that need to be set aside for making Nx64 calls. The max value of this object is limited to the value of the object 'cdspTotalDsp'. If this value is 0, it is not allowed to make any Nx64 call. The default value of this object is 0.")


class _CdspCodecTemplateSupported_Type(Integer32):
    """Custom type cdspCodecTemplateSupported based on Integer32"""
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
        *(("tgw", 1),
          ("cable", 2),
          ("umts3G", 3),
          ("cdma3G", 4),
          ("tgw2", 5),
          ("fmc", 6))
    )


_CdspCodecTemplateSupported_Type.__name__ = "Integer32"
_CdspCodecTemplateSupported_Object = MibTableColumn
cdspCodecTemplateSupported = _CdspCodecTemplateSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 13),
    _CdspCodecTemplateSupported_Type()
)
cdspCodecTemplateSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCodecTemplateSupported.setStatus("current")
if mibBuilder.loadTexts:
    cdspCodecTemplateSupported.setDescription("This object indicates the codec template supported in DSP image. The codec template can be: tgw - Codec template for wireline used in Trunking GateWay application. cable - Codec template for AES (Advanced Encryption Standard) encryption used in cable application. umts3G - Codec template for AMR (Adaptive Multi-Rate) codecs used in 3G UMTS (Universal Mobile Telecommunication System) application. cdma3G - Codec template for EVRC (Enhanced Variable Rate Codec) used in 3G CDMA (Code Division Multiple Access) application. tgw2 - Codec template for iLBC (Internet Low Bandwidth Codec) codec used in Tandem Gateway application. fmc - Codec template for AMR (Adaptive Multi-Rate) codec used in Fixed Mobile Convergence (FMC) application.")
_CdspCardVideoPoolUtilization_Type = Percent
_CdspCardVideoPoolUtilization_Object = MibTableColumn
cdspCardVideoPoolUtilization = _CdspCardVideoPoolUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 14),
    _CdspCardVideoPoolUtilization_Type()
)
cdspCardVideoPoolUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCardVideoPoolUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardVideoPoolUtilization.setDescription("The object indicates the percentage of current DSP video resource pool utilization of the card.")


class _CdspCardVideoPoolUtilizationThreshold_Type(Unsigned32):
    """Custom type cdspCardVideoPoolUtilizationThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CdspCardVideoPoolUtilizationThreshold_Type.__name__ = "Unsigned32"
_CdspCardVideoPoolUtilizationThreshold_Object = MibTableColumn
cdspCardVideoPoolUtilizationThreshold = _CdspCardVideoPoolUtilizationThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 1, 1, 1, 15),
    _CdspCardVideoPoolUtilizationThreshold_Type()
)
cdspCardVideoPoolUtilizationThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspCardVideoPoolUtilizationThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cdspCardVideoPoolUtilizationThreshold.setDescription("This object specifies the threshold of DSP video pool resource usage. When cdspCardVideoPoolUtilization crosses the value of this threshold in the rising direction, cdspVideoUsageNotification is generated. If cdspCardVideoPoolUtilization stays above the value of this threshold, cdspVideoUsageNotification is generated whenever the value of cdspCardVideoPoolUtilization increases, but no notification is sent if when the value of cdspCardVideoPoolUtilization decreases. No notification is sent if cdspCardVideoPoolUtilization crosses the value of this threshold in the falling direction.")
_CdspObjects_ObjectIdentity = ObjectIdentity
cdspObjects = _CdspObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2)
)
_CdspStatusTable_Object = MibTable
cdspStatusTable = _CdspStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdspStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspStatusTable.setDescription("Status information for the DSPs. This status table is used for tracking dangling DSP resources. The dangling DSP channel means that the DSP channel is reserved for serving calls but the channel is not used by active calls. The number of the dangling DSP channels can be computed by 'cdspInUseChannels - cdspActiveChannels'.")
_CdspStatusEntry_Object = MibTableRow
cdspStatusEntry = _CdspStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1)
)
cdspStatusEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cdspStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspStatusEntry.setDescription("An entry in cdspStatusTable indicates the DSP state and alarm conditions. Each entry is created when a DSP is detected on a DSP card. The entry is deleted when the DSP card is deleted. The 'entPhysicalIndex' represents a DSP entity, and the 'entPhysicalClass' is 'other(1)'.")


class _CdspOperState_Type(Integer32):
    """Custom type cdspOperState based on Integer32"""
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
        *(("normal", 1),
          ("shutdown", 2),
          ("congested", 3),
          ("failed", 4))
    )


_CdspOperState_Type.__name__ = "Integer32"
_CdspOperState_Object = MibTableColumn
cdspOperState = _CdspOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 1),
    _CdspOperState_Type()
)
cdspOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspOperState.setStatus("current")
if mibBuilder.loadTexts:
    cdspOperState.setDescription("The current operational state of the DSP. normal - DSP operates normally shutdown - DSP is shutdown due to fatal error congested - DSP does not accept call because the DSP buffer is full failed - DSP failed")
_CdspAlarms_Type = Counter32
_CdspAlarms_Object = MibTableColumn
cdspAlarms = _CdspAlarms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 2),
    _CdspAlarms_Type()
)
cdspAlarms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspAlarms.setStatus("current")
if mibBuilder.loadTexts:
    cdspAlarms.setDescription("The object indicates the accumulated number of DSP Alarms.")


class _CdspLastAlarmCause_Type(Integer32):
    """Custom type cdspLastAlarmCause based on Integer32"""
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
        *(("other", 1),
          ("noAlarm", 2),
          ("dspFatalError", 3),
          ("dspMemoryError", 4),
          ("dspBufferError", 5),
          ("dspDownloadError", 6))
    )


_CdspLastAlarmCause_Type.__name__ = "Integer32"
_CdspLastAlarmCause_Object = MibTableColumn
cdspLastAlarmCause = _CdspLastAlarmCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 3),
    _CdspLastAlarmCause_Type()
)
cdspLastAlarmCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspLastAlarmCause.setStatus("current")
if mibBuilder.loadTexts:
    cdspLastAlarmCause.setDescription("The object indicates the current or last alarm state of DSP. other - none of the following noAlarm - alarm condition had not been detected dspFatalError - DSP fatal error dspMemoryError - DSP memory error is detected dspBufferError - DSP buffer error dspDownloadError - Failed to download software to DSP. The cdspOperState will be set to 'shutdown(2) if the alarm condition of DSP is persistent.")
_CdspLastAlarmCauseText_Type = DisplayString
_CdspLastAlarmCauseText_Object = MibTableColumn
cdspLastAlarmCauseText = _CdspLastAlarmCauseText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 4),
    _CdspLastAlarmCauseText_Type()
)
cdspLastAlarmCauseText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspLastAlarmCauseText.setStatus("current")
if mibBuilder.loadTexts:
    cdspLastAlarmCauseText.setDescription("The object indicates the failure reason for the current or last DSP Alarm. It should be used only for direct, human-readable display and only if a management station is unable to decode the value of cdspLastAlarmCause.")
_CdspLastAlarmTime_Type = TimeStamp
_CdspLastAlarmTime_Object = MibTableColumn
cdspLastAlarmTime = _CdspLastAlarmTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 5),
    _CdspLastAlarmTime_Type()
)
cdspLastAlarmTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspLastAlarmTime.setStatus("current")
if mibBuilder.loadTexts:
    cdspLastAlarmTime.setDescription("The value of sysUpTime when the last DSP Alarm occurred. The value of this object is 0 if the value of cdspLastAlarmCause object is 'noAlarm'.")
_CdspTotalChannels_Type = Unsigned32
_CdspTotalChannels_Object = MibTableColumn
cdspTotalChannels = _CdspTotalChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 6),
    _CdspTotalChannels_Type()
)
cdspTotalChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotalChannels.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotalChannels.setUnits("channels")
if mibBuilder.loadTexts:
    cdspTotalChannels.setDescription("The total number of channels in the DSP. This value is predetermined by the DSP functionality upon initialization. The value of 0 in this object indicates Channelized DSP mode is turned off.")
_CdspInUseChannels_Type = Gauge32
_CdspInUseChannels_Object = MibTableColumn
cdspInUseChannels = _CdspInUseChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 7),
    _CdspInUseChannels_Type()
)
cdspInUseChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspInUseChannels.setStatus("current")
if mibBuilder.loadTexts:
    cdspInUseChannels.setUnits("channels")
if mibBuilder.loadTexts:
    cdspInUseChannels.setDescription("The number of channels that are reserved for serving calls. The value is incremented when the DSP channel is reserved for call setup and is decremented after the DSP channel is free due to call disconnection.")
_CdspActiveChannels_Type = Gauge32
_CdspActiveChannels_Object = MibTableColumn
cdspActiveChannels = _CdspActiveChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 8),
    _CdspActiveChannels_Type()
)
cdspActiveChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspActiveChannels.setStatus("current")
if mibBuilder.loadTexts:
    cdspActiveChannels.setUnits("channels")
if mibBuilder.loadTexts:
    cdspActiveChannels.setDescription("The number of channels that are used by active calls to process media stream. The value is incremented after the reserved DSP channel enters call connection state and is decremented after the call is disconnected.")
_CdspSigBearerChannelSplit_Type = TruthValue
_CdspSigBearerChannelSplit_Object = MibTableColumn
cdspSigBearerChannelSplit = _CdspSigBearerChannelSplit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 9),
    _CdspSigBearerChannelSplit_Type()
)
cdspSigBearerChannelSplit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspSigBearerChannelSplit.setStatus("current")
if mibBuilder.loadTexts:
    cdspSigBearerChannelSplit.setDescription("This object indicates if the DSP channels are splitted for signaling call and bearer call. If the value of this object is 'true' which means that signaling call and bearer call cannot share any DSP channel. This object is not applicable when Channelized DSP mode is turned off.")
_CdspNumCongestionOccurrence_Type = Counter32
_CdspNumCongestionOccurrence_Object = MibTableColumn
cdspNumCongestionOccurrence = _CdspNumCongestionOccurrence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 10),
    _CdspNumCongestionOccurrence_Type()
)
cdspNumCongestionOccurrence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspNumCongestionOccurrence.setStatus("current")
if mibBuilder.loadTexts:
    cdspNumCongestionOccurrence.setDescription("The number of congestion occurred on the DSP. This value is set to 0 when system is reset.")


class _CdspDspNum_Type(Unsigned32):
    """Custom type cdspDspNum based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 252),
    )


_CdspDspNum_Type.__name__ = "Unsigned32"
_CdspDspNum_Object = MibTableColumn
cdspDspNum = _CdspDspNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 1, 1, 11),
    _CdspDspNum_Type()
)
cdspDspNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspDspNum.setStatus("current")
if mibBuilder.loadTexts:
    cdspDspNum.setDescription("This object identifies the DSP number associated with this DSP entity.")
_CdspStatusXTable_Object = MibTable
cdspStatusXTable = _CdspStatusXTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdspStatusXTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspStatusXTable.setDescription("This table provides the additional detailed state and statistics information for a DSP that supports the splitted signalling and bearer channels.")
_CdspStatusXEntry_Object = MibTableRow
cdspStatusXEntry = _CdspStatusXEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cdspStatusXEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspStatusXEntry.setDescription("An entry of this table is created when its associated entry in cdspStatusTable is created and the value of cdspSigBearerChannelSplit object is 'true'.")
_CdspXNumberOfBearerCalls_Type = Gauge32
_CdspXNumberOfBearerCalls_Object = MibTableColumn
cdspXNumberOfBearerCalls = _CdspXNumberOfBearerCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2, 1, 1),
    _CdspXNumberOfBearerCalls_Type()
)
cdspXNumberOfBearerCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspXNumberOfBearerCalls.setStatus("current")
if mibBuilder.loadTexts:
    cdspXNumberOfBearerCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cdspXNumberOfBearerCalls.setDescription("The current number of bearer calls on the DSP.")
_CdspXNumberOfSigCalls_Type = Gauge32
_CdspXNumberOfSigCalls_Object = MibTableColumn
cdspXNumberOfSigCalls = _CdspXNumberOfSigCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2, 1, 2),
    _CdspXNumberOfSigCalls_Type()
)
cdspXNumberOfSigCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspXNumberOfSigCalls.setStatus("current")
if mibBuilder.loadTexts:
    cdspXNumberOfSigCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cdspXNumberOfSigCalls.setDescription("The current number of signaling calls on the DSP.")
_CdspXAvailableBearerBandwidth_Type = Gauge32
_CdspXAvailableBearerBandwidth_Object = MibTableColumn
cdspXAvailableBearerBandwidth = _CdspXAvailableBearerBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2, 1, 3),
    _CdspXAvailableBearerBandwidth_Type()
)
cdspXAvailableBearerBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspXAvailableBearerBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cdspXAvailableBearerBandwidth.setUnits("percent")
if mibBuilder.loadTexts:
    cdspXAvailableBearerBandwidth.setDescription("The percentage of channels on the DSP currently available for bearer calls.")
_CdspXAvailableSigBandwidth_Type = Gauge32
_CdspXAvailableSigBandwidth_Object = MibTableColumn
cdspXAvailableSigBandwidth = _CdspXAvailableSigBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 2, 2, 1, 4),
    _CdspXAvailableSigBandwidth_Type()
)
cdspXAvailableSigBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspXAvailableSigBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cdspXAvailableSigBandwidth.setUnits("percent")
if mibBuilder.loadTexts:
    cdspXAvailableSigBandwidth.setDescription("The percentage of channels on the DSP currently available for signaling calls.")
_CdspMIBNotificationEnables_ObjectIdentity = ObjectIdentity
cdspMIBNotificationEnables = _CdspMIBNotificationEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 3)
)


class _CdspMIBEnableCardStatusNotification_Type(TruthValue):
    """Custom type cdspMIBEnableCardStatusNotification based on TruthValue"""
    defaultValue = 2


_CdspMIBEnableCardStatusNotification_Type.__name__ = "TruthValue"
_CdspMIBEnableCardStatusNotification_Object = MibScalar
cdspMIBEnableCardStatusNotification = _CdspMIBEnableCardStatusNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 3, 1),
    _CdspMIBEnableCardStatusNotification_Type()
)
cdspMIBEnableCardStatusNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspMIBEnableCardStatusNotification.setStatus("current")
if mibBuilder.loadTexts:
    cdspMIBEnableCardStatusNotification.setDescription("This variable controls whether the system produces the cdspMIBCardStateNotification. A false value will prevent DSP card fatal notifications from being generated by this system.")


class _CdspEnableOperStateNotification_Type(TruthValue):
    """Custom type cdspEnableOperStateNotification based on TruthValue"""
    defaultValue = 2


_CdspEnableOperStateNotification_Type.__name__ = "TruthValue"
_CdspEnableOperStateNotification_Object = MibScalar
cdspEnableOperStateNotification = _CdspEnableOperStateNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 3, 2),
    _CdspEnableOperStateNotification_Type()
)
cdspEnableOperStateNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspEnableOperStateNotification.setStatus("current")
if mibBuilder.loadTexts:
    cdspEnableOperStateNotification.setDescription("This variable controls whether the system produces the cdspOperStateNotification. A false value will prevent a DSP operational state notification from being generated by this system.")
_CdspVideoUsageNotificationEnable_Type = TruthValue
_CdspVideoUsageNotificationEnable_Object = MibScalar
cdspVideoUsageNotificationEnable = _CdspVideoUsageNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 3, 3),
    _CdspVideoUsageNotificationEnable_Type()
)
cdspVideoUsageNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVideoUsageNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdspVideoUsageNotificationEnable.setDescription("This object specifies whether the system produces cdspVideoUsageNotification. 'true': Video usage notification is generated by this system. 'false': Video usage notification is not generated by this system.")
_CdspVideoOutOfResourceNotificationEnable_Type = TruthValue
_CdspVideoOutOfResourceNotificationEnable_Object = MibScalar
cdspVideoOutOfResourceNotificationEnable = _CdspVideoOutOfResourceNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 3, 4),
    _CdspVideoOutOfResourceNotificationEnable_Type()
)
cdspVideoOutOfResourceNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVideoOutOfResourceNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdspVideoOutOfResourceNotificationEnable.setDescription("This object specifies whether the system produces cdspVideoOutOfResourceNotification. 'true': Video out-of-resource notification is generated by this system. 'false': Video out-of-resource notification is not generated by this system.")
_CdspVoiceObjects_ObjectIdentity = ObjectIdentity
cdspVoiceObjects = _CdspVoiceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4)
)
_CdspVoiceParamTable_Object = MibTable
cdspVoiceParamTable = _CdspVoiceParamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cdspVoiceParamTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspVoiceParamTable.setDescription("This table contains information on voice call setup related parameters for DSP resource.")
_CdspVoiceParamEntry_Object = MibTableRow
cdspVoiceParamEntry = _CdspVoiceParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1)
)
cdspVoiceParamEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cdspVoiceParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspVoiceParamEntry.setDescription("An entry in the DSP table contains information regarding a single DSP resource associated voice call setup parameters. An entry in this table is created when a DSP is detected and the DSP resource can be used by voice applications. An entry in this table is deleted when the DSP associated card/module is removed from the system. The 'entPhysicalClass' for the entry is 'other'.")


class _CdspRtpSidPayloadType_Type(Integer32):
    """Custom type cdspRtpSidPayloadType based on Integer32"""
    defaultValue = 13

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(13,
              19)
        )
    )
    namedValues = NamedValues(
        *(("decimal", 13),
          ("hexadecimal", 19))
    )


_CdspRtpSidPayloadType_Type.__name__ = "Integer32"
_CdspRtpSidPayloadType_Object = MibTableColumn
cdspRtpSidPayloadType = _CdspRtpSidPayloadType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 1),
    _CdspRtpSidPayloadType_Type()
)
cdspRtpSidPayloadType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtpSidPayloadType.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtpSidPayloadType.setReference("Section 5.1 of RFC2833")
if mibBuilder.loadTexts:
    cdspRtpSidPayloadType.setDescription("This object specifies the RTP (Real Time Protocol) payload type of the SID (Silence Insertion Descriptor) packet that is sent to the remote endpoint at the onset of silence suppression.")


class _CdspRtcpControl_Type(TruthValue):
    """Custom type cdspRtcpControl based on TruthValue"""
    defaultValue = 1


_CdspRtcpControl_Type.__name__ = "TruthValue"
_CdspRtcpControl_Object = MibTableColumn
cdspRtcpControl = _CdspRtcpControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 2),
    _CdspRtcpControl_Type()
)
cdspRtcpControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpControl.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpControl.setReference("Appendix A.7 of RFC1889")
if mibBuilder.loadTexts:
    cdspRtcpControl.setDescription("This objects controls if RTCP (Real Time Control Protocol) will be enabled. If this object is set to 'true', both transmission and reception of RTCP packets are enabled; otherwise, transmission of RTCP packets is disabled while any received RTCP packets are ignored.")


class _CdspRtcpTransInterval_Type(Unsigned32):
    """Custom type cdspRtcpTransInterval based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5000, 65535),
    )


_CdspRtcpTransInterval_Type.__name__ = "Unsigned32"
_CdspRtcpTransInterval_Object = MibTableColumn
cdspRtcpTransInterval = _CdspRtcpTransInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 3),
    _CdspRtcpTransInterval_Type()
)
cdspRtcpTransInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpTransInterval.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpTransInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdspRtcpTransInterval.setReference("Appendix A.7 of RFC1889")
if mibBuilder.loadTexts:
    cdspRtcpTransInterval.setDescription("This attribute specifies the RTCP report interval (defined in RFC1889). It indicates the interval in which the RTCP reports should be sent to the participating members. RTCP reports is sent out in a random interval computed by using 'cdspRtcpTransInterval' and a random number that is between 0.5 and 1.5. This interval timer also serves the purpose of RTP packets receive timer. At every interval multiplier times this interval, where a check is made on a VoIP connection (which is in SENDRECV or RECVONLY xGCP modes) to see if any RTP packets have been received. If not, gateway-initiated DLCX should be sent to the Call Agent. This object is applicable only if 'cdspRtcpControl' is set to 'true'.")


class _CdspRtcpRecvMultiplier_Type(Unsigned32):
    """Custom type cdspRtcpRecvMultiplier based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CdspRtcpRecvMultiplier_Type.__name__ = "Unsigned32"
_CdspRtcpRecvMultiplier_Object = MibTableColumn
cdspRtcpRecvMultiplier = _CdspRtcpRecvMultiplier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 4),
    _CdspRtcpRecvMultiplier_Type()
)
cdspRtcpRecvMultiplier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpRecvMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpRecvMultiplier.setReference("Section 6.2.1 of RFC1889")
if mibBuilder.loadTexts:
    cdspRtcpRecvMultiplier.setDescription("This object specifies an approximate RTCP report interval (defined in RFC 1889) in milliseconds in which the RTCP reports should be sent to the participating members. It specifies how many times the RTCP reports may fail before exception condition activity may be done. In the time elapse of value of this MIB object times the RTCP Report Interval specified by 'cdspRtcpTransInterval', a check will be done on a VoIP connection (which is in SENDRECV or RECVONLY xGCP modes) to see if any RTP packets have been received. If not, gateway-initiated DLCX should be sent to the Call Agent. This object is applicable only if 'cdspRtcpControl' is set to 'true'.")


class _CdspVadAdaptive_Type(TruthValue):
    """Custom type cdspVadAdaptive based on TruthValue"""
    defaultValue = 2


_CdspVadAdaptive_Type.__name__ = "TruthValue"
_CdspVadAdaptive_Object = MibTableColumn
cdspVadAdaptive = _CdspVadAdaptive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 5),
    _CdspVadAdaptive_Type()
)
cdspVadAdaptive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVadAdaptive.setStatus("current")
if mibBuilder.loadTexts:
    cdspVadAdaptive.setDescription("This attribute is used to enable or disable the Adaptive VAD knob of the VAD algorithm. Adaptive VAD works in conjunction with VAD Threshold (cvifcfgMusicOnHoldThreshold from CISCO-VOICE-IF-MIB). When this object set to 'true', VAD Threshold is ignored and the DSP adjusts the threshold automatically according to the background noise level. When the adaptive VAD configuration is 'false', VAD threshold is used directly. The VAD configuration is ignored for all CODECs that contain their own VAD (G.729AB, G.723.1A and GSM-EFR). Likewise, when a channel is configured in ClearChannel mode (Clear Channel is Non-Compression CODEC channel), VAD will automatically be disabled irrespective of the configuration.")


class _CdspDtmfPowerLevel_Type(Integer32):
    """Custom type cdspDtmfPowerLevel based on Integer32"""
    defaultValue = -120

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-250, 30),
    )


_CdspDtmfPowerLevel_Type.__name__ = "Integer32"
_CdspDtmfPowerLevel_Object = MibTableColumn
cdspDtmfPowerLevel = _CdspDtmfPowerLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 6),
    _CdspDtmfPowerLevel_Type()
)
cdspDtmfPowerLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspDtmfPowerLevel.setStatus("current")
if mibBuilder.loadTexts:
    cdspDtmfPowerLevel.setUnits("0.1 dBm")
if mibBuilder.loadTexts:
    cdspDtmfPowerLevel.setReference("Q.23, Q.24, EIA/TIA-464")
if mibBuilder.loadTexts:
    cdspDtmfPowerLevel.setDescription("This object specifies the power level of the low frequency component of DTMF. The power level of the high frequency component of DTMF is relative above or below the value specified in object cdspDtmfPowerTwist. If the value of cdspDtmfPowerTwist is 0, the power level of the high frequency component as well as the low frequency component is specified by this object.")


class _CdspDtmfPowerTwist_Type(Integer32):
    """Custom type cdspDtmfPowerTwist based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-100, 100),
    )


_CdspDtmfPowerTwist_Type.__name__ = "Integer32"
_CdspDtmfPowerTwist_Object = MibTableColumn
cdspDtmfPowerTwist = _CdspDtmfPowerTwist_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 7),
    _CdspDtmfPowerTwist_Type()
)
cdspDtmfPowerTwist.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspDtmfPowerTwist.setStatus("current")
if mibBuilder.loadTexts:
    cdspDtmfPowerTwist.setUnits("0.1 dB")
if mibBuilder.loadTexts:
    cdspDtmfPowerTwist.setReference("Q.23, Q.24, EIA/TIA-464")
if mibBuilder.loadTexts:
    cdspDtmfPowerTwist.setDescription("This object specifies the relative power level of the high frequency component of DTMF. The low frequency group is always fixed to the value specified by cdspDtmfPowerLevel. When this object is set to 0, the power level of both frequency components is set to the same level. When this object is set to a positive value, the power level of the high frequency component is set to relatively higher specified in this object than the low frequency component. For example if cdspDtmfPowerLevel is set to -120(-12 dBm) and this object is set to 50, the power level of the high frequency component becomes -70(-7 dBm). When this object is set to a negative value, the power level of the high frequency component is set to relatively lower specified in this object than the low frequency component. For example if cdspDtmfPowerLevel is set to -120(-12 dBm) and this object is set to -100, the power level of the high frequency component becomes -220(-22 dBm). The power level of the high frequency component has to be in the data range specified in cdspDtmfPowerLevel. For example if cdspDtmfPowerLevel is set to -200(-20 dBm) and this object is set to -100, the power level of the high frequency component will become -300(-30 dBm) which is out of the range (-250..30) of data specified in cdspDtmfPowerLevel, so -100 is illegitimate for this setting.")


class _CdspRtcpTimerControl_Type(Integer32):
    """Custom type cdspRtcpTimerControl based on Integer32"""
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
        *(("disabled", 1),
          ("startImmediately", 2),
          ("startRtpOrRtcpPktRcvd", 3),
          ("startRtcpPktRcvd", 4))
    )


_CdspRtcpTimerControl_Type.__name__ = "Integer32"
_CdspRtcpTimerControl_Object = MibTableColumn
cdspRtcpTimerControl = _CdspRtcpTimerControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 8),
    _CdspRtcpTimerControl_Type()
)
cdspRtcpTimerControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpTimerControl.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpTimerControl.setDescription("This object specifies when the RTCP receive timer is started. disabled - timer is disabled startImmediately - timer starts immediately as soon as RTCP is enabled on the call startRtpOrRtcpPktRcvd - timer starts upon reception of the first RTP or RTCP packet startRtcpPktRcvd - timer starts upon reception of the first RTCP packet")


class _CdspVqmControl_Type(Integer32):
    """Custom type cdspVqmControl based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("rfc3611Vqm", 2),
          ("xnq", 3))
    )


_CdspVqmControl_Type.__name__ = "Integer32"
_CdspVqmControl_Object = MibTableColumn
cdspVqmControl = _CdspVqmControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 9),
    _CdspVqmControl_Type()
)
cdspVqmControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVqmControl.setStatus("current")
if mibBuilder.loadTexts:
    cdspVqmControl.setReference("RFC 3611")
if mibBuilder.loadTexts:
    cdspVqmControl.setDescription("This object is used to disable VQM or enable either RFC 3611 RTCPXR or Extended Network Quality Metrics VQM. disable - VQM is disabled. rfc3611Vqm - RFC 3611 RTCPXR. RTCPXR packet uses extended report block type as defined in RFC3611. xnq - Extended Network Quality Metrics. The difference between RFC 3611 RTCPXR and Extended Network Quality Metrics is the extended report block type used in RTCPXR packets. RFC 3611 RTCPXR uses voip-metrics block type as defined in RFC3611. Extended Network Quality Metrics uses a proprietary block type. If this object is set to 'disabled', the RTP terminations (object cmedxTermTypePkgIds in CISCO-MEGACO-EXT-MIB) on the card cannot be provisioned with the related packages, rtcpxr or pkgXnq, respectively. If this object is set to 'rfc3611Vqm', the RTP terminations (object cmedxTermTypePkgIds in CISCO-MEGACO-EXT-MIB) on the card can include package ID 'rtcpxr (27)' and/or 'xrbm (28)', but can not include package ID 'pkgXnq (32)'. If this object is set to 'xnq', the RTP terminations (object cmedxTermTypePkgIds in CISCO-MEGACO-EXT-MIB) on the card can include package ID 'pkgXnq (32)', but can not include 'rtcpxr (27)' or 'xrbm (28)'.")


class _CdspRtcpXrControl_Type(TruthValue):
    """Custom type cdspRtcpXrControl based on TruthValue"""
    defaultValue = 1


_CdspRtcpXrControl_Type.__name__ = "TruthValue"
_CdspRtcpXrControl_Object = MibTableColumn
cdspRtcpXrControl = _CdspRtcpXrControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 10),
    _CdspRtcpXrControl_Type()
)
cdspRtcpXrControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpXrControl.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpXrControl.setDescription("This object controls if RTCPXR (Real Time Control Protocol Extended Report) is enabled. If this object is set to 'true', both transmission and reception of RTCPXR packets are enabled; otherwise, transmission of RTCPXR packets is disabled while any received RTCPXR packets are ignored. If object cdspVqmControl is set to 'xnq (3)', this object is read-only with the value of 'true'.")


class _CdspRtcpXrTransMultiplier_Type(Unsigned32):
    """Custom type cdspRtcpXrTransMultiplier based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5),
    )


_CdspRtcpXrTransMultiplier_Type.__name__ = "Unsigned32"
_CdspRtcpXrTransMultiplier_Object = MibTableColumn
cdspRtcpXrTransMultiplier = _CdspRtcpXrTransMultiplier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 11),
    _CdspRtcpXrTransMultiplier_Type()
)
cdspRtcpXrTransMultiplier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpXrTransMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpXrTransMultiplier.setDescription("This object is used to configure the RTCPXR report frequency. i.e. how many RTCP packets during the interval of every RTCPXR packet. The RTCPXR report is sent every 'cdspRtcpXrTransMultiplier' of RTCP packet. Example: If RTCP packet is sent every 10 ms(frequency of RTCP packet = 10 ms), and 'cdspRtcpXrTransMultiplier' is set to 3, then RTCPXR is sent every 3x10 ms = 30 ms(frequency of RTCPXR packet = 30 ms). This object is applicable only if 'cdspRtcpXrControl' is set to 'true'. If object cdspVqmControl is set to 'xnq (3)', this object is read-only with the value of '1'.")


class _CdspRtcpXrGminDefault_Type(Unsigned32):
    """Custom type cdspRtcpXrGminDefault based on Unsigned32"""
    defaultValue = 16

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CdspRtcpXrGminDefault_Type.__name__ = "Unsigned32"
_CdspRtcpXrGminDefault_Object = MibTableColumn
cdspRtcpXrGminDefault = _CdspRtcpXrGminDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 12),
    _CdspRtcpXrGminDefault_Type()
)
cdspRtcpXrGminDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpXrGminDefault.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpXrGminDefault.setReference("RFC3611")
if mibBuilder.loadTexts:
    cdspRtcpXrGminDefault.setDescription("This object is the default minimum gap value configured for the IP stream. This object is applicable only if 'cdspVqmControl' is set to 'rfc3611Vqm'.")


class _CdspRtcpXrExtRfactor_Type(Unsigned32):
    """Custom type cdspRtcpXrExtRfactor based on Unsigned32"""
    defaultValue = 127

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdspRtcpXrExtRfactor_Type.__name__ = "Unsigned32"
_CdspRtcpXrExtRfactor_Object = MibTableColumn
cdspRtcpXrExtRfactor = _CdspRtcpXrExtRfactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 13),
    _CdspRtcpXrExtRfactor_Type()
)
cdspRtcpXrExtRfactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspRtcpXrExtRfactor.setStatus("current")
if mibBuilder.loadTexts:
    cdspRtcpXrExtRfactor.setDescription("This object is the external R factor metric value. The value 127 means it is not applicable. This object is applicable only if 'cdspVqmControl' is set to 'rfc3611Vqm'. When 'cdspVqmControl' is not 'rfc3611Vqm', this object is set to 127.")


class _CdspPktLossConcealment_Type(Integer32):
    """Custom type cdspPktLossConcealment based on Integer32"""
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
        *(("none", 1),
          ("simple", 2),
          ("g711A1", 3))
    )


_CdspPktLossConcealment_Type.__name__ = "Integer32"
_CdspPktLossConcealment_Object = MibTableColumn
cdspPktLossConcealment = _CdspPktLossConcealment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 14),
    _CdspPktLossConcealment_Type()
)
cdspPktLossConcealment.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspPktLossConcealment.setStatus("current")
if mibBuilder.loadTexts:
    cdspPktLossConcealment.setReference("ITU G.711 Appendix 1")
if mibBuilder.loadTexts:
    cdspPktLossConcealment.setDescription("This object specifies the packet loss concealment: (1) none: No packet loss concealment applied (2) simple: Cisco Proprietary packet loss concealment (3) g711A1: ITU G.711 Appendix I compliant")


class _CdspVqmThreshSES_Type(Unsigned32):
    """Custom type cdspVqmThreshSES based on Unsigned32"""
    defaultValue = 50

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 1000),
    )


_CdspVqmThreshSES_Type.__name__ = "Unsigned32"
_CdspVqmThreshSES_Object = MibTableColumn
cdspVqmThreshSES = _CdspVqmThreshSES_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 15),
    _CdspVqmThreshSES_Type()
)
cdspVqmThreshSES.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVqmThreshSES.setStatus("current")
if mibBuilder.loadTexts:
    cdspVqmThreshSES.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdspVqmThreshSES.setDescription("This attribute specifies the threshold for Severely Errored Second on VQM. If the total number of milliseconds sampled as bad voice quality in one second period exceeds threshold, then this second is considered a 'severely errored second'. This object is applicable only if 'cdspVqmControl' is set to 'xnq'.")


class _CdspTransparentIpIp_Type(TruthValue):
    """Custom type cdspTransparentIpIp based on TruthValue"""
    defaultValue = 2


_CdspTransparentIpIp_Type.__name__ = "TruthValue"
_CdspTransparentIpIp_Object = MibTableColumn
cdspTransparentIpIp = _CdspTransparentIpIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 16),
    _CdspTransparentIpIp_Type()
)
cdspTransparentIpIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspTransparentIpIp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspTransparentIpIp.setDescription("This attribute is used to enable or disable the transparent mode when establishing a non-transcoding IP-IP connection. The attribute does not apply for the transcoding IP-IP connections. A non-transcoding connection is one where the codec and packetization period are the same between the two IP terminations. When this object is set to 'true', the non-transcoding IP-IP connection is established in such a way that the bearer stream is not interrupted by the gateway. When this object is set to 'false', the non-transcoding IP-IP connection is established in a way the gateway terminates the bearer stream at one leg, and regenerates the bearer stream at the other leg.")


class _CdspVoiceModeIpIp_Type(Integer32):
    """Custom type cdspVoiceModeIpIp based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("fastRoute", 2),
          ("transparent", 3))
    )


_CdspVoiceModeIpIp_Type.__name__ = "Integer32"
_CdspVoiceModeIpIp_Object = MibTableColumn
cdspVoiceModeIpIp = _CdspVoiceModeIpIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 4, 1, 1, 17),
    _CdspVoiceModeIpIp_Type()
)
cdspVoiceModeIpIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspVoiceModeIpIp.setStatus("current")
if mibBuilder.loadTexts:
    cdspVoiceModeIpIp.setDescription("This object specifies the voice mode for IP IP connections. normal : A normal Mode is a transcoding mode for IP-IP connections where the bearer properties will be different on two ends of a call. fastRoute : A voice call will be esatblished in this mode when the codec is same on two ends of a call but packetization period is different. tranparent : A voice call will be established in transparent mode when the all the bearer properties for a voice call are same on the two ends of a call.")
_CdspUtilObjects_ObjectIdentity = ObjectIdentity
cdspUtilObjects = _CdspUtilObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5)
)
_CdspUtilTable_Object = MibTable
cdspUtilTable = _CdspUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cdspUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspUtilTable.setDescription("This table contains DSP utilization information for all the codec families available in codec template currently active on VXSM.")
_CdspUtilEntry_Object = MibTableRow
cdspUtilEntry = _CdspUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5, 1, 1)
)
cdspUtilEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-DSP-MGMT-MIB", "cdspCodecPoolIndex"),
)
if mibBuilder.loadTexts:
    cdspUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspUtilEntry.setDescription("An entry (conceptual row) in cdspUtilTable indicates the DSP capacity usage. Each entry maps to a codec pool family , uniquely identified by cdspCodecPoolIndex, and displays corresponding utilized and available DSP channels. The entry is derived based on the codec families supported (DSP channels consumed by them) in the current codec template i.e the instance of cdspCodecTemplateSupported at start up time by the system.")


class _CdspCodecPoolIndex_Type(Unsigned32):
    """Custom type cdspCodecPoolIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CdspCodecPoolIndex_Type.__name__ = "Unsigned32"
_CdspCodecPoolIndex_Object = MibTableColumn
cdspCodecPoolIndex = _CdspCodecPoolIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5, 1, 1, 1),
    _CdspCodecPoolIndex_Type()
)
cdspCodecPoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdspCodecPoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdspCodecPoolIndex.setDescription("This object identifies a row. Pool index is corresponding to the number of DSP channels utilized. The instance identifier value of this object depends on the codec template supported on this module as indicated by the value of corresponding instance of 'cdspCodecTemplateSupported' of cdspCardStatusTable table. A pool index will map to codec family utilizing pool index number of DSP channels, codecs consuming same number of DSP channels will be part of one family. Based on the value of the corresponding instance of 'cdspCodecTemplateSupported', the possible instance identifier values of 'cdspCodecPollIndex' specific set of codec families: Codec Template Pool Index Codec family tgw 1 G.711 family/HDLC/CCD 3 G.729/G.726/T.38 family 4 G.723 family cable 1 G.711 family/HDLC/T.38 3 iLBC family tgw2 1 G.711 family/HDLC/T.38 3 G.729/G.726/T.38 family 4 iLBC family fmc 1 G.711 family/HDLC/T.38 2 G.729/G.726/T.38 family 3 AMR/EFR family")


class _CdspCurrentUtilCap_Type(Unsigned32):
    """Custom type cdspCurrentUtilCap based on Unsigned32"""
    defaultValue = 0


_CdspCurrentUtilCap_Type.__name__ = "Unsigned32"
_CdspCurrentUtilCap_Object = MibTableColumn
cdspCurrentUtilCap = _CdspCurrentUtilCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5, 1, 1, 2),
    _CdspCurrentUtilCap_Type()
)
cdspCurrentUtilCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCurrentUtilCap.setStatus("current")
if mibBuilder.loadTexts:
    cdspCurrentUtilCap.setDescription("This object indicates the number of DSP channels which are currently being utilized corresponding to active calls on VXSM segregated on the basis of codec families.")


class _CdspCurrentAvlbCap_Type(Unsigned32):
    """Custom type cdspCurrentAvlbCap based on Unsigned32"""
    defaultValue = 0


_CdspCurrentAvlbCap_Type.__name__ = "Unsigned32"
_CdspCurrentAvlbCap_Object = MibTableColumn
cdspCurrentAvlbCap = _CdspCurrentAvlbCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 5, 1, 1, 3),
    _CdspCurrentAvlbCap_Type()
)
cdspCurrentAvlbCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspCurrentAvlbCap.setStatus("current")
if mibBuilder.loadTexts:
    cdspCurrentAvlbCap.setDescription("This object indicates the number of DSP channels which are currently available on VXSM corresponding to a codec family.")
_CdspDspfarmObjects_ObjectIdentity = ObjectIdentity
cdspDspfarmObjects = _CdspDspfarmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6)
)


class _CdspGlobMaxConfTranscodeSess_Type(Unsigned32):
    """Custom type cdspGlobMaxConfTranscodeSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspGlobMaxConfTranscodeSess_Type.__name__ = "Unsigned32"
_CdspGlobMaxConfTranscodeSess_Object = MibScalar
cdspGlobMaxConfTranscodeSess = _CdspGlobMaxConfTranscodeSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 1),
    _CdspGlobMaxConfTranscodeSess_Type()
)
cdspGlobMaxConfTranscodeSess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdspGlobMaxConfTranscodeSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspGlobMaxConfTranscodeSess.setDescription("This object indicates the maximum transcode sessions configured globally for the voice gateway.")


class _CdspGlobMaxAvailTranscodeSess_Type(Unsigned32):
    """Custom type cdspGlobMaxAvailTranscodeSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspGlobMaxAvailTranscodeSess_Type.__name__ = "Unsigned32"
_CdspGlobMaxAvailTranscodeSess_Object = MibScalar
cdspGlobMaxAvailTranscodeSess = _CdspGlobMaxAvailTranscodeSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 2),
    _CdspGlobMaxAvailTranscodeSess_Type()
)
cdspGlobMaxAvailTranscodeSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspGlobMaxAvailTranscodeSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspGlobMaxAvailTranscodeSess.setDescription("This object indicates the total number of available sessions from the maximum transcode sessions configured globally for the voice gateway.")
_CdspTranscodeProfileTable_Object = MibTable
cdspTranscodeProfileTable = _CdspTranscodeProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cdspTranscodeProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileTable.setDescription("This table contains information about each transcode DSPFarm profile. It gives the maximum number of transcode sessions configured and the number of available sessions per profile.")
_CdspTranscodeProfileEntry_Object = MibTableRow
cdspTranscodeProfileEntry = _CdspTranscodeProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1)
)
cdspTranscodeProfileEntry.setIndexNames(
    (0, "CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileId"),
)
if mibBuilder.loadTexts:
    cdspTranscodeProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileEntry.setDescription("An entry in cdspTranscodeProfileTable indicates the transcode DSPFarm profile maximum configured sessions and available sessions. Each DSPFarm transcode profile configured in the voice gateway forms a new entry to this table. The entry is deleted when the transcode DSPFarm profile is deleted. A new entry to this table can be created and an existing entry can be deleted using object cdspTranscodeProfileRowStatus indexed with a profile number.")


class _CdspTranscodeProfileMaxCodec_Type(Unsigned32):
    """Custom type cdspTranscodeProfileMaxCodec based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdspTranscodeProfileMaxCodec_Type.__name__ = "Unsigned32"
_CdspTranscodeProfileMaxCodec_Object = MibTableColumn
cdspTranscodeProfileMaxCodec = _CdspTranscodeProfileMaxCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 1),
    _CdspTranscodeProfileMaxCodec_Type()
)
cdspTranscodeProfileMaxCodec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxCodec.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxCodec.setUnits("codecs")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxCodec.setDescription("This object indicates the maximum number of codecs to be configured in the DSPFarm transcode profile.")


class _CdspTranscodeProfileId_Type(Unsigned32):
    """Custom type cdspTranscodeProfileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdspTranscodeProfileId_Type.__name__ = "Unsigned32"
_CdspTranscodeProfileId_Object = MibTableColumn
cdspTranscodeProfileId = _CdspTranscodeProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 2),
    _CdspTranscodeProfileId_Type()
)
cdspTranscodeProfileId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdspTranscodeProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileId.setDescription("This object indicates the profile number of the DSPFarm transcode profile.")
_CdspTranscodeProfileMaxConfSess_Type = Unsigned32
_CdspTranscodeProfileMaxConfSess_Object = MibTableColumn
cdspTranscodeProfileMaxConfSess = _CdspTranscodeProfileMaxConfSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 3),
    _CdspTranscodeProfileMaxConfSess_Type()
)
cdspTranscodeProfileMaxConfSess.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxConfSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxConfSess.setUnits("sessions")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxConfSess.setDescription("This object indicates the maximum transcode sessions configured on the DSPFarm transcode profile for the voice gateway.")


class _CdspTranscodeProfileMaxAvailSess_Type(Unsigned32):
    """Custom type cdspTranscodeProfileMaxAvailSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspTranscodeProfileMaxAvailSess_Type.__name__ = "Unsigned32"
_CdspTranscodeProfileMaxAvailSess_Object = MibTableColumn
cdspTranscodeProfileMaxAvailSess = _CdspTranscodeProfileMaxAvailSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 4),
    _CdspTranscodeProfileMaxAvailSess_Type()
)
cdspTranscodeProfileMaxAvailSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxAvailSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileMaxAvailSess.setDescription("This object indicates the total number of available transcode sessions per transcode profile from the configured maximum transcode sessions per transcode profile for the voice gateway.")
_CdspTranscodeProfileRowStatus_Type = RowStatus
_CdspTranscodeProfileRowStatus_Object = MibTableColumn
cdspTranscodeProfileRowStatus = _CdspTranscodeProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 5),
    _CdspTranscodeProfileRowStatus_Type()
)
cdspTranscodeProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspTranscodeProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileRowStatus.setDescription("This object is used to create a new entry or delete an existing entry in cdspTranscodeProfileTable. The storage type for all the entries created would be volatile. To retain the configured entries. One must write the configuration to memory in the voice gateway.")
_CdspTranscodeResourceId_Type = Unsigned32
_CdspTranscodeResourceId_Object = MibTableColumn
cdspTranscodeResourceId = _CdspTranscodeResourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 6),
    _CdspTranscodeResourceId_Type()
)
cdspTranscodeResourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeResourceId.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeResourceId.setDescription("The object indicates resource ID in the DSPFarm transcode profile")
_CdspTranscodeDescription_Type = SnmpAdminString
_CdspTranscodeDescription_Object = MibTableColumn
cdspTranscodeDescription = _CdspTranscodeDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 7),
    _CdspTranscodeDescription_Type()
)
cdspTranscodeDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeDescription.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeDescription.setDescription("The object indicates description of DSPFarm transcode profile.")


class _CdspTranscodeService_Type(Integer32):
    """Custom type cdspTranscodeService based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("nonSecure", 1),
          ("secure", 2))
    )


_CdspTranscodeService_Type.__name__ = "Integer32"
_CdspTranscodeService_Object = MibTableColumn
cdspTranscodeService = _CdspTranscodeService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 8),
    _CdspTranscodeService_Type()
)
cdspTranscodeService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeService.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeService.setDescription("This object indicates the profile service type of the DSPFarm transcode profile.")


class _CdspTranscodeAdminState_Type(Integer32):
    """Custom type cdspTranscodeAdminState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2))
    )


_CdspTranscodeAdminState_Type.__name__ = "Integer32"
_CdspTranscodeAdminState_Object = MibTableColumn
cdspTranscodeAdminState = _CdspTranscodeAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 9),
    _CdspTranscodeAdminState_Type()
)
cdspTranscodeAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspTranscodeAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeAdminState.setDescription("This object specifies the admin state of the DSPFarm transcode profile")


class _CdspTranscodeApplication_Type(Integer32):
    """Custom type cdspTranscodeApplication based on Integer32"""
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
          ("sccp", 2),
          ("sbc", 3),
          ("cube", 4),
          ("other", 5))
    )


_CdspTranscodeApplication_Type.__name__ = "Integer32"
_CdspTranscodeApplication_Object = MibTableColumn
cdspTranscodeApplication = _CdspTranscodeApplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 10),
    _CdspTranscodeApplication_Type()
)
cdspTranscodeApplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeApplication.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeApplication.setDescription("This object indicates the application used by the DSPFarm transcode profile")


class _CdspTranscodeApplicationStatus_Type(Integer32):
    """Custom type cdspTranscodeApplicationStatus based on Integer32"""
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
        *(("none", 1),
          ("done", 2),
          ("activeInProgress", 3),
          ("activeInDown", 4),
          ("notDone", 5),
          ("invalid", 6))
    )


_CdspTranscodeApplicationStatus_Type.__name__ = "Integer32"
_CdspTranscodeApplicationStatus_Object = MibTableColumn
cdspTranscodeApplicationStatus = _CdspTranscodeApplicationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 3, 1, 11),
    _CdspTranscodeApplicationStatus_Type()
)
cdspTranscodeApplicationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTranscodeApplicationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeApplicationStatus.setDescription("The object indicates application Status of DSPFarm transcode profile.")
_CdspMtpProfileTable_Object = MibTable
cdspMtpProfileTable = _CdspMtpProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cdspMtpProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileTable.setDescription("This table contains information about each MTP DSPFarm profile. It gives the maximum number of MTP sessions configured and the number of available sessions per profile.")
_CdspMtpProfileEntry_Object = MibTableRow
cdspMtpProfileEntry = _CdspMtpProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1)
)
cdspMtpProfileEntry.setIndexNames(
    (0, "CISCO-DSP-MGMT-MIB", "cdspMtpProfileId"),
)
if mibBuilder.loadTexts:
    cdspMtpProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileEntry.setDescription("An entry in cdspMtpProfileTable indicates the MTP DSPFarm profile maximum configured sessions and available sessions. Each DSPFarm MTP profile configured in the voice gateway forms a new entry to this table. The entry is deleted when the MTP DSPFarm profile is deleted. A new entry to this table can be created and an existing entry can be deleted using object cdspMtpProfileRowStatus indexed with a profile number.")


class _CdspMtpProfileId_Type(Unsigned32):
    """Custom type cdspMtpProfileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdspMtpProfileId_Type.__name__ = "Unsigned32"
_CdspMtpProfileId_Object = MibTableColumn
cdspMtpProfileId = _CdspMtpProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 1),
    _CdspMtpProfileId_Type()
)
cdspMtpProfileId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdspMtpProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileId.setDescription("This object indicates the profile number of the DSPFarm MTP profile.")


class _CdspMtpProfileMaxConfSoftSess_Type(Unsigned32):
    """Custom type cdspMtpProfileMaxConfSoftSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspMtpProfileMaxConfSoftSess_Type.__name__ = "Unsigned32"
_CdspMtpProfileMaxConfSoftSess_Object = MibTableColumn
cdspMtpProfileMaxConfSoftSess = _CdspMtpProfileMaxConfSoftSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 2),
    _CdspMtpProfileMaxConfSoftSess_Type()
)
cdspMtpProfileMaxConfSoftSess.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfSoftSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfSoftSess.setUnits("sessions")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfSoftSess.setDescription("This object indicates the maximum MTP software sessions configured per DSPFarm MTP profile for the voice gateway.")


class _CdspMtpProfileMaxConfHardSess_Type(Unsigned32):
    """Custom type cdspMtpProfileMaxConfHardSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspMtpProfileMaxConfHardSess_Type.__name__ = "Unsigned32"
_CdspMtpProfileMaxConfHardSess_Object = MibTableColumn
cdspMtpProfileMaxConfHardSess = _CdspMtpProfileMaxConfHardSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 3),
    _CdspMtpProfileMaxConfHardSess_Type()
)
cdspMtpProfileMaxConfHardSess.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfHardSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfHardSess.setUnits("sessions")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxConfHardSess.setDescription("This object indicates the maximum MTP hardware sessions configured per DSPFarm MTP profile for the voice gateway.")


class _CdspMtpProfileMaxAvailHardSess_Type(Unsigned32):
    """Custom type cdspMtpProfileMaxAvailHardSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspMtpProfileMaxAvailHardSess_Type.__name__ = "Unsigned32"
_CdspMtpProfileMaxAvailHardSess_Object = MibTableColumn
cdspMtpProfileMaxAvailHardSess = _CdspMtpProfileMaxAvailHardSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 4),
    _CdspMtpProfileMaxAvailHardSess_Type()
)
cdspMtpProfileMaxAvailHardSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailHardSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailHardSess.setUnits("sessions")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailHardSess.setDescription("This object indicates the total number of available MTP Hardware sessions per MTP profile from the configured maximum MTP sessions per MTP profile for the voice gateway.")
_CdspMtpProfileRowStatus_Type = RowStatus
_CdspMtpProfileRowStatus_Object = MibTableColumn
cdspMtpProfileRowStatus = _CdspMtpProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 5),
    _CdspMtpProfileRowStatus_Type()
)
cdspMtpProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspMtpProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileRowStatus.setDescription("This object is used to create a new entry or delete an existing entry in cdspMtpProfileTable. The storage type for all the entries created would be volatile. To retain the configured entries. One must write the configuration to memory in the voice gateway.")
_CdspMtpResourceId_Type = Unsigned32
_CdspMtpResourceId_Object = MibTableColumn
cdspMtpResourceId = _CdspMtpResourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 6),
    _CdspMtpResourceId_Type()
)
cdspMtpResourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpResourceId.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpResourceId.setDescription("The object indicates resource ID in the DSPFarm MTP profile")
_CdspMtpDescription_Type = SnmpAdminString
_CdspMtpDescription_Object = MibTableColumn
cdspMtpDescription = _CdspMtpDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 7),
    _CdspMtpDescription_Type()
)
cdspMtpDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpDescription.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpDescription.setDescription("The object indicates description of DSPFarm MTP profile.")


class _CdspMtpService_Type(Integer32):
    """Custom type cdspMtpService based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("nonSecure", 1),
          ("secure", 2))
    )


_CdspMtpService_Type.__name__ = "Integer32"
_CdspMtpService_Object = MibTableColumn
cdspMtpService = _CdspMtpService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 8),
    _CdspMtpService_Type()
)
cdspMtpService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpService.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpService.setDescription("This object indicates the profile service type of the DSPFarm Mtp profile.")


class _CdspMtpAdminState_Type(Integer32):
    """Custom type cdspMtpAdminState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2))
    )


_CdspMtpAdminState_Type.__name__ = "Integer32"
_CdspMtpAdminState_Object = MibTableColumn
cdspMtpAdminState = _CdspMtpAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 9),
    _CdspMtpAdminState_Type()
)
cdspMtpAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspMtpAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpAdminState.setDescription("This object specifies the admin state of the DSPFarm MTP profile")


class _CdspMtpApplication_Type(Integer32):
    """Custom type cdspMtpApplication based on Integer32"""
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
          ("sccp", 2),
          ("sbc", 3),
          ("cube", 4),
          ("other", 5))
    )


_CdspMtpApplication_Type.__name__ = "Integer32"
_CdspMtpApplication_Object = MibTableColumn
cdspMtpApplication = _CdspMtpApplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 10),
    _CdspMtpApplication_Type()
)
cdspMtpApplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpApplication.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpApplication.setDescription("This object indicates the Application used by the DSPFarm MTP profile")


class _CdspMtpApplicationStatus_Type(Integer32):
    """Custom type cdspMtpApplicationStatus based on Integer32"""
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
        *(("none", 1),
          ("done", 2),
          ("activeInProgress", 3),
          ("activeInDown", 4),
          ("notDone", 5),
          ("invalid", 6))
    )


_CdspMtpApplicationStatus_Type.__name__ = "Integer32"
_CdspMtpApplicationStatus_Object = MibTableColumn
cdspMtpApplicationStatus = _CdspMtpApplicationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 11),
    _CdspMtpApplicationStatus_Type()
)
cdspMtpApplicationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpApplicationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpApplicationStatus.setDescription("The object indicates application Status of DSPFarm MTP profile.")
_CdspMtpProfileMaxCodec_Type = Unsigned32
_CdspMtpProfileMaxCodec_Object = MibTableColumn
cdspMtpProfileMaxCodec = _CdspMtpProfileMaxCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 12),
    _CdspMtpProfileMaxCodec_Type()
)
cdspMtpProfileMaxCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxCodec.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxCodec.setUnits("codecs")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxCodec.setDescription("This object specifies maximum number of codecs to be configured in the DSPFarm MTP profile.")
_CdspMtpProfileMaxAvailSoftSess_Type = Unsigned32
_CdspMtpProfileMaxAvailSoftSess_Object = MibTableColumn
cdspMtpProfileMaxAvailSoftSess = _CdspMtpProfileMaxAvailSoftSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 4, 1, 13),
    _CdspMtpProfileMaxAvailSoftSess_Type()
)
cdspMtpProfileMaxAvailSoftSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailSoftSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailSoftSess.setUnits("sessions")
if mibBuilder.loadTexts:
    cdspMtpProfileMaxAvailSoftSess.setDescription("This object indicates the total number of available MTP Software sessions per MTP profile from the configured maximum MTP sessions per MTP profile for the voice gateway.")
_CdspConferenceProfileTable_Object = MibTable
cdspConferenceProfileTable = _CdspConferenceProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5)
)
if mibBuilder.loadTexts:
    cdspConferenceProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileTable.setDescription("This table contains information about each conference DSPFarm profile. It gives the maximum number of conference sessions configured and the number of available sessions per profile.")
_CdspConferenceProfileEntry_Object = MibTableRow
cdspConferenceProfileEntry = _CdspConferenceProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1)
)
cdspConferenceProfileEntry.setIndexNames(
    (0, "CISCO-DSP-MGMT-MIB", "cdspConferenceProfileId"),
)
if mibBuilder.loadTexts:
    cdspConferenceProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileEntry.setDescription("An entry in cdspConferenceProfileTable indicates the conference DSPFarm profile maximum configured sessions and available sessions. Each DSPFarm conference profile configured in the voice gateway forms a new entry to this table. The entry is deleted when the conference DSPFarm profile is deleted. A new entry to this table can be created and an existing entry can be deleted using object cdspConferenceProfileRowStatus indexed with a profile number.")


class _CdspConferenceProfileId_Type(Unsigned32):
    """Custom type cdspConferenceProfileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdspConferenceProfileId_Type.__name__ = "Unsigned32"
_CdspConferenceProfileId_Object = MibTableColumn
cdspConferenceProfileId = _CdspConferenceProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 1),
    _CdspConferenceProfileId_Type()
)
cdspConferenceProfileId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdspConferenceProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileId.setDescription("This object indicates the profile number of the DSPFarm conference profile.")
_CdspConferenceResourceId_Type = Unsigned32
_CdspConferenceResourceId_Object = MibTableColumn
cdspConferenceResourceId = _CdspConferenceResourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 2),
    _CdspConferenceResourceId_Type()
)
cdspConferenceResourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceResourceId.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceResourceId.setDescription("The object indicates resource ID in the DSPFarm conference profile.")
_CdspConferenceDescription_Type = SnmpAdminString
_CdspConferenceDescription_Object = MibTableColumn
cdspConferenceDescription = _CdspConferenceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 3),
    _CdspConferenceDescription_Type()
)
cdspConferenceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceDescription.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceDescription.setDescription("The object indicates description of DSPFarm conference profile.")


class _CdspConferenceService_Type(Integer32):
    """Custom type cdspConferenceService based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("nonSecure", 1),
          ("secure", 2))
    )


_CdspConferenceService_Type.__name__ = "Integer32"
_CdspConferenceService_Object = MibTableColumn
cdspConferenceService = _CdspConferenceService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 4),
    _CdspConferenceService_Type()
)
cdspConferenceService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceService.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceService.setDescription("This object indicates the profile service type of the DSPFarm conference profile.")


class _CdspConferenceAdminState_Type(Integer32):
    """Custom type cdspConferenceAdminState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2))
    )


_CdspConferenceAdminState_Type.__name__ = "Integer32"
_CdspConferenceAdminState_Object = MibTableColumn
cdspConferenceAdminState = _CdspConferenceAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 5),
    _CdspConferenceAdminState_Type()
)
cdspConferenceAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspConferenceAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceAdminState.setDescription("This object specifies the admin state of the DSPFarm conference profile.")


class _CdspConferenceApplication_Type(Integer32):
    """Custom type cdspConferenceApplication based on Integer32"""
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
          ("sccp", 2),
          ("sbc", 3),
          ("cube", 4),
          ("other", 5))
    )


_CdspConferenceApplication_Type.__name__ = "Integer32"
_CdspConferenceApplication_Object = MibTableColumn
cdspConferenceApplication = _CdspConferenceApplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 6),
    _CdspConferenceApplication_Type()
)
cdspConferenceApplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceApplication.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceApplication.setDescription("This object indicates the application used by the DSPFarm conference profile.")


class _CdspConferenceApplicationStatus_Type(Integer32):
    """Custom type cdspConferenceApplicationStatus based on Integer32"""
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
        *(("none", 1),
          ("done", 2),
          ("activeInProgress", 3),
          ("activeInDown", 4),
          ("notDone", 5),
          ("invalid", 6))
    )


_CdspConferenceApplicationStatus_Type.__name__ = "Integer32"
_CdspConferenceApplicationStatus_Object = MibTableColumn
cdspConferenceApplicationStatus = _CdspConferenceApplicationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 7),
    _CdspConferenceApplicationStatus_Type()
)
cdspConferenceApplicationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceApplicationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceApplicationStatus.setDescription("The object indicates application Status of DSPFarm conference profile.")


class _CdspConferenceProfileMaxCodec_Type(Unsigned32):
    """Custom type cdspConferenceProfileMaxCodec based on Unsigned32"""
    defaultValue = 0


_CdspConferenceProfileMaxCodec_Type.__name__ = "Unsigned32"
_CdspConferenceProfileMaxCodec_Object = MibTableColumn
cdspConferenceProfileMaxCodec = _CdspConferenceProfileMaxCodec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 8),
    _CdspConferenceProfileMaxCodec_Type()
)
cdspConferenceProfileMaxCodec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxCodec.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxCodec.setUnits("codecs")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxCodec.setDescription("This object specifies maximum number of codecs to be configured in the DSPFarm conference profile.")


class _CdspConferenceProfileMaxConfSess_Type(Unsigned32):
    """Custom type cdspConferenceProfileMaxConfSess based on Unsigned32"""
    defaultValue = 0


_CdspConferenceProfileMaxConfSess_Type.__name__ = "Unsigned32"
_CdspConferenceProfileMaxConfSess_Object = MibTableColumn
cdspConferenceProfileMaxConfSess = _CdspConferenceProfileMaxConfSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 9),
    _CdspConferenceProfileMaxConfSess_Type()
)
cdspConferenceProfileMaxConfSess.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxConfSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxConfSess.setDescription("This object specifies the maximum conference sessions configured on the DSPFarm conference profile for the voice gateway.")
_CdspConferenceProfileMaxAvailSess_Type = Unsigned32
_CdspConferenceProfileMaxAvailSess_Object = MibTableColumn
cdspConferenceProfileMaxAvailSess = _CdspConferenceProfileMaxAvailSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 10),
    _CdspConferenceProfileMaxAvailSess_Type()
)
cdspConferenceProfileMaxAvailSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxAvailSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileMaxAvailSess.setDescription("This object indicates the total number of available conference sessions per conference profile from the configured maximum conference sessions per conference profile for the voice gateway.")


class _CdspConferenceProfileStorageType_Type(StorageType):
    """Custom type cdspConferenceProfileStorageType based on StorageType"""
    defaultValue = 3


_CdspConferenceProfileStorageType_Type.__name__ = "StorageType"
_CdspConferenceProfileStorageType_Object = MibTableColumn
cdspConferenceProfileStorageType = _CdspConferenceProfileStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 11),
    _CdspConferenceProfileStorageType_Type()
)
cdspConferenceProfileStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspConferenceProfileStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CdspConferenceProfileRowStatus_Type = RowStatus
_CdspConferenceProfileRowStatus_Object = MibTableColumn
cdspConferenceProfileRowStatus = _CdspConferenceProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 6, 5, 1, 12),
    _CdspConferenceProfileRowStatus_Type()
)
cdspConferenceProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdspConferenceProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileRowStatus.setDescription("This object is used to create a new entry or delete an existing entry in cdspConferenceProfileTable. The storage type for all the entries created would be volatile. To retain the configured entries. One must write the configuration to memory in the voice gateway.")
_CdspDspfarmUtilObjects_ObjectIdentity = ObjectIdentity
cdspDspfarmUtilObjects = _CdspDspfarmUtilObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 7)
)


class _CdspTotAvailTranscodeSess_Type(Unsigned32):
    """Custom type cdspTotAvailTranscodeSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspTotAvailTranscodeSess_Type.__name__ = "Unsigned32"
_CdspTotAvailTranscodeSess_Object = MibScalar
cdspTotAvailTranscodeSess = _CdspTotAvailTranscodeSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 7, 1),
    _CdspTotAvailTranscodeSess_Type()
)
cdspTotAvailTranscodeSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotAvailTranscodeSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotAvailTranscodeSess.setDescription("This object indicates the total number of transcode sessions available for the voice gateway. The value is equal to summation of all the values returned by transcode profile object cdspTranscodeProfileMaxAvailSess.")


class _CdspTotUnusedTranscodeSess_Type(Unsigned32):
    """Custom type cdspTotUnusedTranscodeSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspTotUnusedTranscodeSess_Type.__name__ = "Unsigned32"
_CdspTotUnusedTranscodeSess_Object = MibScalar
cdspTotUnusedTranscodeSess = _CdspTotUnusedTranscodeSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 7, 2),
    _CdspTotUnusedTranscodeSess_Type()
)
cdspTotUnusedTranscodeSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotUnusedTranscodeSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotUnusedTranscodeSess.setDescription("This object indicates the total number of unused transcode sessions.")


class _CdspTotAvailMtpSess_Type(Unsigned32):
    """Custom type cdspTotAvailMtpSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspTotAvailMtpSess_Type.__name__ = "Unsigned32"
_CdspTotAvailMtpSess_Object = MibScalar
cdspTotAvailMtpSess = _CdspTotAvailMtpSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 7, 3),
    _CdspTotAvailMtpSess_Type()
)
cdspTotAvailMtpSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotAvailMtpSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotAvailMtpSess.setDescription("This object indicates the total number of MTP sessions available for the voice gateway. The value is equal to summation of all the values returned by MTP profile object cdspMtpProfileMaxAvailHardSess.")


class _CdspTotUnusedMtpSess_Type(Unsigned32):
    """Custom type cdspTotUnusedMtpSess based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdspTotUnusedMtpSess_Type.__name__ = "Unsigned32"
_CdspTotUnusedMtpSess_Object = MibScalar
cdspTotUnusedMtpSess = _CdspTotUnusedMtpSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 1, 7, 4),
    _CdspTotUnusedMtpSess_Type()
)
cdspTotUnusedMtpSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdspTotUnusedMtpSess.setStatus("current")
if mibBuilder.loadTexts:
    cdspTotUnusedMtpSess.setDescription("This object indicates the total number of unused MTP sessions.")
_CdspMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cdspMIBNotificationPrefix = _CdspMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2)
)
_CdspMIBNotifications_ObjectIdentity = ObjectIdentity
cdspMIBNotifications = _CdspMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2, 0)
)
_CdspMgmtConformance_ObjectIdentity = ObjectIdentity
cdspMgmtConformance = _CdspMgmtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3)
)
_CdspMgmtCompliances_ObjectIdentity = ObjectIdentity
cdspMgmtCompliances = _CdspMgmtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1)
)
_CdspMgmtGroups_ObjectIdentity = ObjectIdentity
cdspMgmtGroups = _CdspMgmtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2)
)
cdspStatusEntry.registerAugmentions(
    ("CISCO-DSP-MGMT-MIB",
     "cdspStatusXEntry")
)
cdspStatusXEntry.setIndexNames(*cdspStatusEntry.getIndexNames())

# Managed Objects groups

cdspMgmtGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 1)
)
cdspMgmtGeneralInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardIndex"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardState"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardResourceUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardLastHiWaterUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardLastResetTime"),
        ("CISCO-DSP-MGMT-MIB", "cdspOperState"),
        ("CISCO-DSP-MGMT-MIB", "cdspAlarms"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmCause"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmCauseText"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmTime"),
        ("CISCO-DSP-MGMT-MIB", "cdspMIBEnableCardStatusNotification"))
)
if mibBuilder.loadTexts:
    cdspMgmtGeneralInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspMgmtGeneralInfoGroup.setDescription("A collection of objects providing the Digital Signal Processing related information.")

cdspChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 2)
)
cdspChannelGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardMaxChanPerDSP"),
        ("CISCO-DSP-MGMT-MIB", "cdspTotalChannels"),
        ("CISCO-DSP-MGMT-MIB", "cdspInUseChannels"),
        ("CISCO-DSP-MGMT-MIB", "cdspActiveChannels"))
)
if mibBuilder.loadTexts:
    cdspChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspChannelGroup.setDescription("A collection of objects providing information specific for multiple channels per DSP.")

cdspMgmtExtGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 3)
)
cdspMgmtExtGeneralInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspTotalDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspFailedDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspCongestedDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspNormalDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspSwitchOverThreshold"),
        ("CISCO-DSP-MGMT-MIB", "cdspNx64Dsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspNum"))
)
if mibBuilder.loadTexts:
    cdspMgmtExtGeneralInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspMgmtExtGeneralInfoGroup.setDescription("A collection of objects providing information for DSP.")

cdspVoiceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 4)
)
cdspVoiceInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspRtpSidPayloadType"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpTransInterval"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpRecvMultiplier"),
        ("CISCO-DSP-MGMT-MIB", "cdspVadAdaptive"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerLevel"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerTwist"))
)
if mibBuilder.loadTexts:
    cdspVoiceInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspVoiceInfoGroup.setDescription("A collection of objects providing DSP voice application parameters.")

cdspChannelExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 6)
)
cdspChannelExtGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspSigBearerChannelSplit"),
        ("CISCO-DSP-MGMT-MIB", "cdspNumCongestionOccurrence"),
        ("CISCO-DSP-MGMT-MIB", "cdspXNumberOfBearerCalls"),
        ("CISCO-DSP-MGMT-MIB", "cdspXNumberOfSigCalls"),
        ("CISCO-DSP-MGMT-MIB", "cdspXAvailableBearerBandwidth"),
        ("CISCO-DSP-MGMT-MIB", "cdspXAvailableSigBandwidth"))
)
if mibBuilder.loadTexts:
    cdspChannelExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspChannelExtGroup.setDescription("A collection of objects providing DSP channels splitting information.")

cdspVoiceInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 7)
)
cdspVoiceInfoGroupRev1.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspRtpSidPayloadType"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpTransInterval"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpRecvMultiplier"),
        ("CISCO-DSP-MGMT-MIB", "cdspVadAdaptive"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerLevel"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerTwist"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpTimerControl"))
)
if mibBuilder.loadTexts:
    cdspVoiceInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspVoiceInfoGroupRev1.setDescription("A collection of objects providing DSP voice application parameters.")

cdspMgmtExtGeneralInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 8)
)
cdspMgmtExtGeneralInfoGroupRev1.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspTotalDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspFailedDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspCongestedDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspNormalDsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspSwitchOverThreshold"),
        ("CISCO-DSP-MGMT-MIB", "cdspNx64Dsp"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspNum"),
        ("CISCO-DSP-MGMT-MIB", "cdspCodecTemplateSupported"))
)
if mibBuilder.loadTexts:
    cdspMgmtExtGeneralInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cdspMgmtExtGeneralInfoGroupRev1.setDescription("This group replaces cdspMgmtExtGeneralInfoGroup. A collection of objects providing information for DSP.")

cdspMgmtGeneralInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 9)
)
cdspMgmtGeneralInfoGroupRev1.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardIndex"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardState"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardResourceUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardLastHiWaterUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardLastResetTime"),
        ("CISCO-DSP-MGMT-MIB", "cdspOperState"),
        ("CISCO-DSP-MGMT-MIB", "cdspAlarms"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmCause"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmCauseText"),
        ("CISCO-DSP-MGMT-MIB", "cdspLastAlarmTime"),
        ("CISCO-DSP-MGMT-MIB", "cdspMIBEnableCardStatusNotification"),
        ("CISCO-DSP-MGMT-MIB", "cdspEnableOperStateNotification"))
)
if mibBuilder.loadTexts:
    cdspMgmtGeneralInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cdspMgmtGeneralInfoGroupRev1.setDescription("A collection of objects providing the Digital Signal Processing related information.")

cdspVQMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 11)
)
cdspVQMGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspVqmControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpXrControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpXrTransMultiplier"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpXrGminDefault"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpXrExtRfactor"),
        ("CISCO-DSP-MGMT-MIB", "cdspVqmThreshSES"))
)
if mibBuilder.loadTexts:
    cdspVQMGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspVQMGroup.setDescription("This group includs VQM (Voice Quality Monitor) related information. It is mandatory only if VQM is supported.")

cdspVoiceInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 12)
)
cdspVoiceInfoGroupRev2.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspRtpSidPayloadType"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpTransInterval"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpRecvMultiplier"),
        ("CISCO-DSP-MGMT-MIB", "cdspVadAdaptive"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerLevel"),
        ("CISCO-DSP-MGMT-MIB", "cdspDtmfPowerTwist"),
        ("CISCO-DSP-MGMT-MIB", "cdspRtcpTimerControl"),
        ("CISCO-DSP-MGMT-MIB", "cdspPktLossConcealment"))
)
if mibBuilder.loadTexts:
    cdspVoiceInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cdspVoiceInfoGroupRev2.setDescription("A collection of objects providing DSP voice application parameters.")

cdspTransCodingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 13)
)
cdspTransCodingGroup.setObjects(
    ("CISCO-DSP-MGMT-MIB", "cdspTransparentIpIp")
)
if mibBuilder.loadTexts:
    cdspTransCodingGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdspTransCodingGroup.setDescription("A collection of objects providing DSP transcoding related parameters.")

cdspTransCodingGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 14)
)
cdspTransCodingGroup1.setObjects(
    ("CISCO-DSP-MGMT-MIB", "cdspVoiceModeIpIp")
)
if mibBuilder.loadTexts:
    cdspTransCodingGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cdspTransCodingGroup1.setDescription("A collection of objects providing DSP transcoding related parameters for voice.")

cdspUtilInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 15)
)
cdspUtilInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCurrentUtilCap"),
        ("CISCO-DSP-MGMT-MIB", "cdspCurrentAvlbCap"))
)
if mibBuilder.loadTexts:
    cdspUtilInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspUtilInfoGroup.setDescription("A collection of objects providing DSP codec capacity usage .")

cdspDspfarmInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 16)
)
cdspDspfarmInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspGlobMaxConfTranscodeSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspGlobMaxAvailTranscodeSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileRowStatus"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileMaxConfSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileMaxAvailSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileRowStatus"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileMaxConfSoftSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileMaxConfHardSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileMaxAvailHardSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTotAvailTranscodeSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTotUnusedTranscodeSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTotAvailMtpSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspTotUnusedMtpSess"))
)
if mibBuilder.loadTexts:
    cdspDspfarmInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspDspfarmInfoGroup.setDescription("A collection of objects providing DSPFarm session configuration, availability and utilization.")

cdspMgmtVideoInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 18)
)
cdspMgmtVideoInfoGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilizationThreshold"),
        ("CISCO-DSP-MGMT-MIB", "cdspVideoUsageNotificationEnable"),
        ("CISCO-DSP-MGMT-MIB", "cdspVideoOutOfResourceNotificationEnable"))
)
if mibBuilder.loadTexts:
    cdspMgmtVideoInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspMgmtVideoInfoGroup.setDescription("A collection of objects related to DSP video resource.")

cdspTranscodeProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 19)
)
cdspTranscodeProfileGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspTranscodeResourceId"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeDescription"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeService"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeAdminState"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeApplication"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileMaxCodec"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileMaxCodec"))
)
if mibBuilder.loadTexts:
    cdspTranscodeProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspTranscodeProfileGroup.setDescription("This group provides DSPFarm Transcode session related parameters.")

cdspMtpProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 20)
)
cdspMtpProfileGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMtpResourceId"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpDescription"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpService"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpAdminState"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpApplication"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpApplicationStatus"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileMaxCodec"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileMaxAvailSoftSess"))
)
if mibBuilder.loadTexts:
    cdspMtpProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspMtpProfileGroup.setDescription("This group provides DSPFarm MTP session related parameters.")

cdspConferenceProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 21)
)
cdspConferenceProfileGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspConferenceResourceId"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceDescription"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceService"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceAdminState"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceApplication"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceApplicationStatus"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileMaxCodec"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileMaxConfSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileMaxAvailSess"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileStorageType"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cdspConferenceProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdspConferenceProfileGroup.setDescription("This group provides DSPFarm conference session related parameters.")


# Notification objects

cdspMIBCardStateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2, 0, 1)
)
cdspMIBCardStateNotification.setObjects(
    ("CISCO-DSP-MGMT-MIB", "cdspCardState")
)
if mibBuilder.loadTexts:
    cdspMIBCardStateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspMIBCardStateNotification.setDescription("A cdspMIBCardStateNotification is sent when the cdspCardState enters into normal(1) state and enters into or exits from fatal(4) state.")

cdspOperStateNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2, 0, 2)
)
cdspOperStateNotification.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspOperState"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    cdspOperStateNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspOperStateNotification.setDescription("A cdspOperStateNotification is sent when the cdspOperState enters into normal(1) state or shutdown(2) state. The value of entPhysicalName contains the name of the DSP.")

cdspVideoUsageNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2, 0, 3)
)
cdspVideoUsageNotification.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilizationThreshold"))
)
if mibBuilder.loadTexts:
    cdspVideoUsageNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspVideoUsageNotification.setDescription("This notification is sent when cdspCardVideoPoolUtilization reaches the specified threshold (cdspCardVideoPoolUtilizationThreshold). cdspCardVideoPoolUtilization indicates the DSP video pool usage at the time this notification is sent. cdspCardVideoPoolUtilizationThreshold indicates the threshold configured to trigger this notification. DSP video pool resource usage (cdspCardVideoPoolUtilization) is updated and compared against the threshold (cdspCardVideoPoolUtilizationThreshold) in the events below: 1. A call that requires DSP video resource connects. 2. A call that requires DSP video resource disconnects. 3. DSPFarm profile for video resource is enabled. 4. DSPFarm profile for video resource is disabled. During comparison, if usage is larger than threshold, this notification is generated.")

cdspVideoOutOfResourceNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 2, 0, 4)
)
cdspVideoOutOfResourceNotification.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilization"),
        ("CISCO-DSP-MGMT-MIB", "cdspCardVideoPoolUtilizationThreshold"))
)
if mibBuilder.loadTexts:
    cdspVideoOutOfResourceNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspVideoOutOfResourceNotification.setDescription("A cdspVideoOutOfResourceNotification is sent when there is not enough DSP resource in the video pool of the system for video services. cdspCardVideoPoolUtilization indicates the DSP video pool usage at the time this notification is sent. cdspCardVideoPoolUtilizationThreshold indicates the threshold configured to trigger this notification. DSP video resources required is computed for each incoming call that requires DSP video resources. If there is not enough video resource, this call will not have any video capabilities and is treated as audio-only; and this notification is generated.")


# Notifications groups

cdspMgmtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 5)
)
cdspMgmtNotificationsGroup.setObjects(
    ("CISCO-DSP-MGMT-MIB", "cdspMIBCardStateNotification")
)
if mibBuilder.loadTexts:
    cdspMgmtNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtNotificationsGroup.setDescription("The notifications which a DSP Management entity is required to implement.")

cdspMgmtNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 10)
)
cdspMgmtNotificationsGroupRev1.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMIBCardStateNotification"),
        ("CISCO-DSP-MGMT-MIB", "cdspOperStateNotification"))
)
if mibBuilder.loadTexts:
    cdspMgmtNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspMgmtNotificationsGroupRev1.setDescription("The notifications which a DSP Management entity is required to implement.")

cdspMgmtVideoNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 2, 17)
)
cdspMgmtVideoNotificationsGroup.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspVideoUsageNotification"),
        ("CISCO-DSP-MGMT-MIB", "cdspVideoOutOfResourceNotification"))
)
if mibBuilder.loadTexts:
    cdspMgmtVideoNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspMgmtVideoNotificationsGroup.setDescription("A collection of notifications related to DSP video resource.")


# Agent capabilities


# Module compliance

cdspMgmtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 1)
)
cdspMgmtCompliance.setObjects(
    ("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroup")
)
if mibBuilder.loadTexts:
    cdspMgmtCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtCompliance.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 2)
)
cdspMgmtComplianceRev1.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev1.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 3)
)
cdspMgmtComplianceRev2.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev2.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 4)
)
cdspMgmtComplianceRev3.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev1"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev3.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 5)
)
cdspMgmtComplianceRev4.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev1"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev4.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs. This replaces cdspMgmtComplianceRev3.")

cdspMgmtComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 6)
)
cdspMgmtComplianceRev5.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev5.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs. This replaces cdspMgmtComplianceRev4.")

cdspMgmtComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 7)
)
cdspMgmtComplianceRev6.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev6.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs. This replaces cdspMgmtComplianceRev5.")

cdspMgmtComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 8)
)
cdspMgmtComplianceRev7.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev7.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs. This replaces cdspMgmtComplianceRev5.")

cdspMgmtComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 9)
)
cdspMgmtComplianceRev8.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup1"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev8.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 10)
)
cdspMgmtComplianceRev9.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup1"),
        ("CISCO-DSP-MGMT-MIB", "cdspUtilInfoGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev9.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 11)
)
cdspMgmtComplianceRev10.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup1"),
        ("CISCO-DSP-MGMT-MIB", "cdspUtilInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspfarmInfoGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev10.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 12)
)
cdspMgmtComplianceRev11.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup1"),
        ("CISCO-DSP-MGMT-MIB", "cdspUtilInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspfarmInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtVideoInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtVideoNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev11.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")

cdspMgmtComplianceRev12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 86, 3, 1, 13)
)
cdspMgmtComplianceRev12.setObjects(
      *(("CISCO-DSP-MGMT-MIB", "cdspMgmtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtNotificationsGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtExtGeneralInfoGroupRev1"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspChannelExtGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVQMGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspVoiceInfoGroupRev2"),
        ("CISCO-DSP-MGMT-MIB", "cdspTransCodingGroup1"),
        ("CISCO-DSP-MGMT-MIB", "cdspUtilInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspDspfarmInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtVideoInfoGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMgmtVideoNotificationsGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspMtpProfileGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspConferenceProfileGroup"),
        ("CISCO-DSP-MGMT-MIB", "cdspTranscodeProfileGroup"))
)
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev12.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdspMgmtComplianceRev12.setDescription("The compliance statement for systems that contain a Cisco DSP card and its associated DSPs.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DSP-MGMT-MIB",
    **{"ciscoDspMgmtMIB": ciscoDspMgmtMIB,
       "cdspMgmtNotifications": cdspMgmtNotifications,
       "cdspMgmtObjects": cdspMgmtObjects,
       "cdspCardObjects": cdspCardObjects,
       "cdspCardStatusTable": cdspCardStatusTable,
       "cdspCardStatusEntry": cdspCardStatusEntry,
       "cdspCardIndex": cdspCardIndex,
       "cdspCardState": cdspCardState,
       "cdspCardResourceUtilization": cdspCardResourceUtilization,
       "cdspCardLastHiWaterUtilization": cdspCardLastHiWaterUtilization,
       "cdspCardLastResetTime": cdspCardLastResetTime,
       "cdspCardMaxChanPerDSP": cdspCardMaxChanPerDSP,
       "cdspTotalDsp": cdspTotalDsp,
       "cdspFailedDsp": cdspFailedDsp,
       "cdspDspSwitchOverThreshold": cdspDspSwitchOverThreshold,
       "cdspCongestedDsp": cdspCongestedDsp,
       "cdspNormalDsp": cdspNormalDsp,
       "cdspNx64Dsp": cdspNx64Dsp,
       "cdspCodecTemplateSupported": cdspCodecTemplateSupported,
       "cdspCardVideoPoolUtilization": cdspCardVideoPoolUtilization,
       "cdspCardVideoPoolUtilizationThreshold": cdspCardVideoPoolUtilizationThreshold,
       "cdspObjects": cdspObjects,
       "cdspStatusTable": cdspStatusTable,
       "cdspStatusEntry": cdspStatusEntry,
       "cdspOperState": cdspOperState,
       "cdspAlarms": cdspAlarms,
       "cdspLastAlarmCause": cdspLastAlarmCause,
       "cdspLastAlarmCauseText": cdspLastAlarmCauseText,
       "cdspLastAlarmTime": cdspLastAlarmTime,
       "cdspTotalChannels": cdspTotalChannels,
       "cdspInUseChannels": cdspInUseChannels,
       "cdspActiveChannels": cdspActiveChannels,
       "cdspSigBearerChannelSplit": cdspSigBearerChannelSplit,
       "cdspNumCongestionOccurrence": cdspNumCongestionOccurrence,
       "cdspDspNum": cdspDspNum,
       "cdspStatusXTable": cdspStatusXTable,
       "cdspStatusXEntry": cdspStatusXEntry,
       "cdspXNumberOfBearerCalls": cdspXNumberOfBearerCalls,
       "cdspXNumberOfSigCalls": cdspXNumberOfSigCalls,
       "cdspXAvailableBearerBandwidth": cdspXAvailableBearerBandwidth,
       "cdspXAvailableSigBandwidth": cdspXAvailableSigBandwidth,
       "cdspMIBNotificationEnables": cdspMIBNotificationEnables,
       "cdspMIBEnableCardStatusNotification": cdspMIBEnableCardStatusNotification,
       "cdspEnableOperStateNotification": cdspEnableOperStateNotification,
       "cdspVideoUsageNotificationEnable": cdspVideoUsageNotificationEnable,
       "cdspVideoOutOfResourceNotificationEnable": cdspVideoOutOfResourceNotificationEnable,
       "cdspVoiceObjects": cdspVoiceObjects,
       "cdspVoiceParamTable": cdspVoiceParamTable,
       "cdspVoiceParamEntry": cdspVoiceParamEntry,
       "cdspRtpSidPayloadType": cdspRtpSidPayloadType,
       "cdspRtcpControl": cdspRtcpControl,
       "cdspRtcpTransInterval": cdspRtcpTransInterval,
       "cdspRtcpRecvMultiplier": cdspRtcpRecvMultiplier,
       "cdspVadAdaptive": cdspVadAdaptive,
       "cdspDtmfPowerLevel": cdspDtmfPowerLevel,
       "cdspDtmfPowerTwist": cdspDtmfPowerTwist,
       "cdspRtcpTimerControl": cdspRtcpTimerControl,
       "cdspVqmControl": cdspVqmControl,
       "cdspRtcpXrControl": cdspRtcpXrControl,
       "cdspRtcpXrTransMultiplier": cdspRtcpXrTransMultiplier,
       "cdspRtcpXrGminDefault": cdspRtcpXrGminDefault,
       "cdspRtcpXrExtRfactor": cdspRtcpXrExtRfactor,
       "cdspPktLossConcealment": cdspPktLossConcealment,
       "cdspVqmThreshSES": cdspVqmThreshSES,
       "cdspTransparentIpIp": cdspTransparentIpIp,
       "cdspVoiceModeIpIp": cdspVoiceModeIpIp,
       "cdspUtilObjects": cdspUtilObjects,
       "cdspUtilTable": cdspUtilTable,
       "cdspUtilEntry": cdspUtilEntry,
       "cdspCodecPoolIndex": cdspCodecPoolIndex,
       "cdspCurrentUtilCap": cdspCurrentUtilCap,
       "cdspCurrentAvlbCap": cdspCurrentAvlbCap,
       "cdspDspfarmObjects": cdspDspfarmObjects,
       "cdspGlobMaxConfTranscodeSess": cdspGlobMaxConfTranscodeSess,
       "cdspGlobMaxAvailTranscodeSess": cdspGlobMaxAvailTranscodeSess,
       "cdspTranscodeProfileTable": cdspTranscodeProfileTable,
       "cdspTranscodeProfileEntry": cdspTranscodeProfileEntry,
       "cdspTranscodeProfileMaxCodec": cdspTranscodeProfileMaxCodec,
       "cdspTranscodeProfileId": cdspTranscodeProfileId,
       "cdspTranscodeProfileMaxConfSess": cdspTranscodeProfileMaxConfSess,
       "cdspTranscodeProfileMaxAvailSess": cdspTranscodeProfileMaxAvailSess,
       "cdspTranscodeProfileRowStatus": cdspTranscodeProfileRowStatus,
       "cdspTranscodeResourceId": cdspTranscodeResourceId,
       "cdspTranscodeDescription": cdspTranscodeDescription,
       "cdspTranscodeService": cdspTranscodeService,
       "cdspTranscodeAdminState": cdspTranscodeAdminState,
       "cdspTranscodeApplication": cdspTranscodeApplication,
       "cdspTranscodeApplicationStatus": cdspTranscodeApplicationStatus,
       "cdspMtpProfileTable": cdspMtpProfileTable,
       "cdspMtpProfileEntry": cdspMtpProfileEntry,
       "cdspMtpProfileId": cdspMtpProfileId,
       "cdspMtpProfileMaxConfSoftSess": cdspMtpProfileMaxConfSoftSess,
       "cdspMtpProfileMaxConfHardSess": cdspMtpProfileMaxConfHardSess,
       "cdspMtpProfileMaxAvailHardSess": cdspMtpProfileMaxAvailHardSess,
       "cdspMtpProfileRowStatus": cdspMtpProfileRowStatus,
       "cdspMtpResourceId": cdspMtpResourceId,
       "cdspMtpDescription": cdspMtpDescription,
       "cdspMtpService": cdspMtpService,
       "cdspMtpAdminState": cdspMtpAdminState,
       "cdspMtpApplication": cdspMtpApplication,
       "cdspMtpApplicationStatus": cdspMtpApplicationStatus,
       "cdspMtpProfileMaxCodec": cdspMtpProfileMaxCodec,
       "cdspMtpProfileMaxAvailSoftSess": cdspMtpProfileMaxAvailSoftSess,
       "cdspConferenceProfileTable": cdspConferenceProfileTable,
       "cdspConferenceProfileEntry": cdspConferenceProfileEntry,
       "cdspConferenceProfileId": cdspConferenceProfileId,
       "cdspConferenceResourceId": cdspConferenceResourceId,
       "cdspConferenceDescription": cdspConferenceDescription,
       "cdspConferenceService": cdspConferenceService,
       "cdspConferenceAdminState": cdspConferenceAdminState,
       "cdspConferenceApplication": cdspConferenceApplication,
       "cdspConferenceApplicationStatus": cdspConferenceApplicationStatus,
       "cdspConferenceProfileMaxCodec": cdspConferenceProfileMaxCodec,
       "cdspConferenceProfileMaxConfSess": cdspConferenceProfileMaxConfSess,
       "cdspConferenceProfileMaxAvailSess": cdspConferenceProfileMaxAvailSess,
       "cdspConferenceProfileStorageType": cdspConferenceProfileStorageType,
       "cdspConferenceProfileRowStatus": cdspConferenceProfileRowStatus,
       "cdspDspfarmUtilObjects": cdspDspfarmUtilObjects,
       "cdspTotAvailTranscodeSess": cdspTotAvailTranscodeSess,
       "cdspTotUnusedTranscodeSess": cdspTotUnusedTranscodeSess,
       "cdspTotAvailMtpSess": cdspTotAvailMtpSess,
       "cdspTotUnusedMtpSess": cdspTotUnusedMtpSess,
       "cdspMIBNotificationPrefix": cdspMIBNotificationPrefix,
       "cdspMIBNotifications": cdspMIBNotifications,
       "cdspMIBCardStateNotification": cdspMIBCardStateNotification,
       "cdspOperStateNotification": cdspOperStateNotification,
       "cdspVideoUsageNotification": cdspVideoUsageNotification,
       "cdspVideoOutOfResourceNotification": cdspVideoOutOfResourceNotification,
       "cdspMgmtConformance": cdspMgmtConformance,
       "cdspMgmtCompliances": cdspMgmtCompliances,
       "cdspMgmtCompliance": cdspMgmtCompliance,
       "cdspMgmtComplianceRev1": cdspMgmtComplianceRev1,
       "cdspMgmtComplianceRev2": cdspMgmtComplianceRev2,
       "cdspMgmtComplianceRev3": cdspMgmtComplianceRev3,
       "cdspMgmtComplianceRev4": cdspMgmtComplianceRev4,
       "cdspMgmtComplianceRev5": cdspMgmtComplianceRev5,
       "cdspMgmtComplianceRev6": cdspMgmtComplianceRev6,
       "cdspMgmtComplianceRev7": cdspMgmtComplianceRev7,
       "cdspMgmtComplianceRev8": cdspMgmtComplianceRev8,
       "cdspMgmtComplianceRev9": cdspMgmtComplianceRev9,
       "cdspMgmtComplianceRev10": cdspMgmtComplianceRev10,
       "cdspMgmtComplianceRev11": cdspMgmtComplianceRev11,
       "cdspMgmtComplianceRev12": cdspMgmtComplianceRev12,
       "cdspMgmtGroups": cdspMgmtGroups,
       "cdspMgmtGeneralInfoGroup": cdspMgmtGeneralInfoGroup,
       "cdspChannelGroup": cdspChannelGroup,
       "cdspMgmtExtGeneralInfoGroup": cdspMgmtExtGeneralInfoGroup,
       "cdspVoiceInfoGroup": cdspVoiceInfoGroup,
       "cdspMgmtNotificationsGroup": cdspMgmtNotificationsGroup,
       "cdspChannelExtGroup": cdspChannelExtGroup,
       "cdspVoiceInfoGroupRev1": cdspVoiceInfoGroupRev1,
       "cdspMgmtExtGeneralInfoGroupRev1": cdspMgmtExtGeneralInfoGroupRev1,
       "cdspMgmtGeneralInfoGroupRev1": cdspMgmtGeneralInfoGroupRev1,
       "cdspMgmtNotificationsGroupRev1": cdspMgmtNotificationsGroupRev1,
       "cdspVQMGroup": cdspVQMGroup,
       "cdspVoiceInfoGroupRev2": cdspVoiceInfoGroupRev2,
       "cdspTransCodingGroup": cdspTransCodingGroup,
       "cdspTransCodingGroup1": cdspTransCodingGroup1,
       "cdspUtilInfoGroup": cdspUtilInfoGroup,
       "cdspDspfarmInfoGroup": cdspDspfarmInfoGroup,
       "cdspMgmtVideoNotificationsGroup": cdspMgmtVideoNotificationsGroup,
       "cdspMgmtVideoInfoGroup": cdspMgmtVideoInfoGroup,
       "cdspTranscodeProfileGroup": cdspTranscodeProfileGroup,
       "cdspMtpProfileGroup": cdspMtpProfileGroup,
       "cdspConferenceProfileGroup": cdspConferenceProfileGroup}
)
