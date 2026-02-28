# SNMP MIB module (CISCO-ITP-GTCAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GTCAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:14 2026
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

(cgspCLLICode,
 cgspEventSequenceNumber,
 cgspInstDisplayName,
 cgspInstNetwork) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspCLLICode",
    "cgspEventSequenceNumber",
    "cgspInstDisplayName",
    "cgspInstNetwork")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoGtcapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695)
)
if mibBuilder.loadTexts:
    ciscoGtcapMIB.setRevisions(
        ("2008-12-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoGtcapMIB.setLastUpdated("200812240000Z")
if mibBuilder.loadTexts:
    ciscoGtcapMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGtcapMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoGtcapMIB.setDescription("The MIB for Transaction Capabilities(TCAP) messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. This MIB provides information specified in ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 Signalling point. The relevant ITU documents describing this technology is the ITU Q series, ITU Q.771: Functional Description of Transaction Capabilities to ITU Q.775: Guidelines for Using Transaction Capabilities. This MIB consists of the following tables: Instance Table TCAP Utilization table TCAP Protocol Transaction Errors Received Table TCAP Protocol Transaction Errors Sent Table TCAP Protocol Component Errors Table TCAP User Errors Received Table TCAP User Errors Sent Table Abbreviations: ANSI - American National Standards Institute CLLI - Common-Language Location Identification GP - General Problem IP - Invoke Problem ITU - International Telecommunication Union MAP - SS7 Mobile Application Part. This layer provides mobility procedures to SS7 network applications. MAP is generically used to refer to both GSM-MAP, and the IS-41-D MAP Protocol. RRP - Return Result Problem REP - Return Error Problem TCAP - Transaction Capabilities Application Part. The application layer of the SS7 signalling protocol. TC - Transaction Capabiliities TID - Transaction Identifier TP - Transaction Problem.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CItpTcTCAPUser(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Transaction Capabilities Application Part User."


# MIB Managed Objects in the order of their OIDs

_CiscoGtcapMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGtcapMIBNotifs = _CiscoGtcapMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0)
)
_CiscoGtcapMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGtcapMIBObjects = _CiscoGtcapMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1)
)
_CgtcapScalars_ObjectIdentity = ObjectIdentity
cgtcapScalars = _CgtcapScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1)
)


class _CgtcapTranErrorNotifEnabled_Type(TruthValue):
    """Custom type cgtcapTranErrorNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgtcapTranErrorNotifEnabled_Type.__name__ = "TruthValue"
_CgtcapTranErrorNotifEnabled_Object = MibScalar
cgtcapTranErrorNotifEnabled = _CgtcapTranErrorNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 1),
    _CgtcapTranErrorNotifEnabled_Type()
)
cgtcapTranErrorNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapTranErrorNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapTranErrorNotifEnabled.setDescription("The notification truth value. 'true' Indicates that the following TCAP error notifications are enabled. ciscoGtcapProtoErrTranAbortRcvd, ciscoGtcapProtoErrTranAbortSent. 'false' Indicates that the TCAP Transaction error notification generation is disabled.")


class _CgtcapCompErrorNotifEnabled_Type(TruthValue):
    """Custom type cgtcapCompErrorNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgtcapCompErrorNotifEnabled_Type.__name__ = "TruthValue"
_CgtcapCompErrorNotifEnabled_Object = MibScalar
cgtcapCompErrorNotifEnabled = _CgtcapCompErrorNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 2),
    _CgtcapCompErrorNotifEnabled_Type()
)
cgtcapCompErrorNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapCompErrorNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapCompErrorNotifEnabled.setDescription("The notification truth value. 'true' Indicates that the following TCAP error notifications are enabled. ciscoGtcapProtoErrCompRejectRcvd, ciscoGtcapProtoErrCompRejectRcvd. 'false' Indicates that the TCAP Component error notification generation is disabled.")


class _CgtcapUsrErrorNotifEnabled_Type(TruthValue):
    """Custom type cgtcapUsrErrorNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgtcapUsrErrorNotifEnabled_Type.__name__ = "TruthValue"
_CgtcapUsrErrorNotifEnabled_Object = MibScalar
cgtcapUsrErrorNotifEnabled = _CgtcapUsrErrorNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 3),
    _CgtcapUsrErrorNotifEnabled_Type()
)
cgtcapUsrErrorNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapUsrErrorNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrErrorNotifEnabled.setDescription("The notification truth value. 'true' Indicates that the following TCAP error notifications are enabled. ciscoGtcapTCUserErrRejectRcvd, ciscoGtcapTCUserErrRejectSent. 'false' Indicates that the TCAP User error notification generation is disabled.")


class _CgtcapThreshldExcdNotifEnabled_Type(TruthValue):
    """Custom type cgtcapThreshldExcdNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgtcapThreshldExcdNotifEnabled_Type.__name__ = "TruthValue"
_CgtcapThreshldExcdNotifEnabled_Object = MibScalar
cgtcapThreshldExcdNotifEnabled = _CgtcapThreshldExcdNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 4),
    _CgtcapThreshldExcdNotifEnabled_Type()
)
cgtcapThreshldExcdNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapThreshldExcdNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapThreshldExcdNotifEnabled.setDescription("The notification truth value. 'true' Indicates that ciscoGtcapActiveTranExceedThreshold notification generation is enabled. 'false' Indicates that ciscoGtcapActiveTranExceedThreshold notification generation is disabled.")


class _CgtcapNotifWindowTime_Type(Integer32):
    """Custom type cgtcapNotifWindowTime based on Integer32"""
    defaultValue = 900

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CgtcapNotifWindowTime_Type.__name__ = "Integer32"
_CgtcapNotifWindowTime_Object = MibScalar
cgtcapNotifWindowTime = _CgtcapNotifWindowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 5),
    _CgtcapNotifWindowTime_Type()
)
cgtcapNotifWindowTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapNotifWindowTime.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapNotifWindowTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgtcapNotifWindowTime.setDescription("This object specifies the time interval used to monitor the following notifications: ciscoGtcapProtoErrTranAbortRcvd, ciscoGtcapProtoErrTranAbortSent, ciscoGtcapProtoErrCompRejectRcvd, ciscoGtcapProtoErrCompRejectRcvd, ciscoGtcapTCUserErrRejectRcvd, ciscoGtcapTCUserErrRejectSent, ciscoGtcapActiveTranExceedThreshold for specific signalling point instance. The first occurrence of these notifications are sent and the further occurrences of notifications in this interval are suppressed. At the end of this interval, notifications are sent with total number of errors encountered during this interval.")


class _CgtcapUtilSampleInterval_Type(Integer32):
    """Custom type cgtcapUtilSampleInterval based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(300, 86400),
    )


_CgtcapUtilSampleInterval_Type.__name__ = "Integer32"
_CgtcapUtilSampleInterval_Object = MibScalar
cgtcapUtilSampleInterval = _CgtcapUtilSampleInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 6),
    _CgtcapUtilSampleInterval_Type()
)
cgtcapUtilSampleInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgtcapUtilSampleInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilSampleInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cgtcapUtilSampleInterval.setDescription("This object specifies the time interval used to monitor the utilization of TCAP transactions. Changes to the polling interval will take effect after the completion of the current sample interval.")


class _CgtcapStatsInterval_Type(Unsigned32):
    """Custom type cgtcapStatsInterval based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(10, 3600),
    )


_CgtcapStatsInterval_Type.__name__ = "Unsigned32"
_CgtcapStatsInterval_Object = MibScalar
cgtcapStatsInterval = _CgtcapStatsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 1, 7),
    _CgtcapStatsInterval_Type()
)
cgtcapStatsInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapStatsInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapStatsInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cgtcapStatsInterval.setDescription("For distributed platforms, the value in seconds specifies how often information on measurements will be refreshed on supervisor. The valid range for distributed platforms is from 10 seconds to 1 hour. For a single processor platform, the value will be always zero.")
_CgtcapInst_ObjectIdentity = ObjectIdentity
cgtcapInst = _CgtcapInst_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2)
)
_CgtcapInstTable_Object = MibTable
cgtcapInstTable = _CgtcapInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgtcapInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTable.setDescription("TCAP information per instance of signalling point.")
_CgtcapInstTableEntry_Object = MibTableRow
cgtcapInstTableEntry = _CgtcapInstTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1)
)
cgtcapInstTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgtcapInstTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTableEntry.setDescription("Transaction Capabilities information per instance of signalling point.")
_CgtcapInstTotalTCMsgsSent_Type = Counter32
_CgtcapInstTotalTCMsgsSent_Object = MibTableColumn
cgtcapInstTotalTCMsgsSent = _CgtcapInstTotalTCMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 1),
    _CgtcapInstTotalTCMsgsSent_Type()
)
cgtcapInstTotalTCMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsSent.setDescription("Total number of transaction messages sent from the local TCAP (Q752/13.1 bis).")
_CgtcapInstTotalTCMsgsRcvd_Type = Counter32
_CgtcapInstTotalTCMsgsRcvd_Object = MibTableColumn
cgtcapInstTotalTCMsgsRcvd = _CgtcapInstTotalTCMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 2),
    _CgtcapInstTotalTCMsgsRcvd_Type()
)
cgtcapInstTotalTCMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstTotalTCMsgsRcvd.setDescription("Total number of transaction messages received from the remote TCAP (Q752/13.2 bis).")
_CgtcapInstTotalCompSent_Type = Counter32
_CgtcapInstTotalCompSent_Object = MibTableColumn
cgtcapInstTotalCompSent = _CgtcapInstTotalCompSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 3),
    _CgtcapInstTotalCompSent_Type()
)
cgtcapInstTotalCompSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompSent.setUnits("components")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompSent.setDescription("Total number of Components sent from the local TCAP (Q752/13.3).")
_CgtcapInstTotalCompRcvd_Type = Counter32
_CgtcapInstTotalCompRcvd_Object = MibTableColumn
cgtcapInstTotalCompRcvd = _CgtcapInstTotalCompRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 4),
    _CgtcapInstTotalCompRcvd_Type()
)
cgtcapInstTotalCompRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompRcvd.setUnits("components")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstTotalCompRcvd.setDescription("Total number of Components received from the remote TCAP (Q752/13.4).")
_CgtcapInstActiveExceedThresholds_Type = Counter32
_CgtcapInstActiveExceedThresholds_Object = MibTableColumn
cgtcapInstActiveExceedThresholds = _CgtcapInstActiveExceedThresholds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 5),
    _CgtcapInstActiveExceedThresholds_Type()
)
cgtcapInstActiveExceedThresholds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstActiveExceedThresholds.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstActiveExceedThresholds.setUnits("occurences")
if mibBuilder.loadTexts:
    cgtcapInstActiveExceedThresholds.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstActiveExceedThresholds.setDescription("Total number of times the number of open transactions exceeded the Signalling point threshold (Q752/13.11).")
_CgtcapInstUnidirectionalTranRcvd_Type = Counter32
_CgtcapInstUnidirectionalTranRcvd_Object = MibTableColumn
cgtcapInstUnidirectionalTranRcvd = _CgtcapInstUnidirectionalTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 6),
    _CgtcapInstUnidirectionalTranRcvd_Type()
)
cgtcapInstUnidirectionalTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranRcvd.setDescription("Total number of Unidirectional type transactions received (Q752/13.1).")
_CgtcapInstUnidirectionalTranSent_Type = Counter32
_CgtcapInstUnidirectionalTranSent_Object = MibTableColumn
cgtcapInstUnidirectionalTranSent = _CgtcapInstUnidirectionalTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 7),
    _CgtcapInstUnidirectionalTranSent_Type()
)
cgtcapInstUnidirectionalTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstUnidirectionalTranSent.setDescription("Total number of Unidirectional type transactions sent (Q752/13.2).")
_CgtcapInstBeginQueryTranRcvd_Type = Counter32
_CgtcapInstBeginQueryTranRcvd_Object = MibTableColumn
cgtcapInstBeginQueryTranRcvd = _CgtcapInstBeginQueryTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 8),
    _CgtcapInstBeginQueryTranRcvd_Type()
)
cgtcapInstBeginQueryTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranRcvd.setDescription("Total number of Begin(ITU) or Query(ANSI) type transactions received (Q752/13.1).")
_CgtcapInstBeginQueryTranSent_Type = Counter32
_CgtcapInstBeginQueryTranSent_Object = MibTableColumn
cgtcapInstBeginQueryTranSent = _CgtcapInstBeginQueryTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 9),
    _CgtcapInstBeginQueryTranSent_Type()
)
cgtcapInstBeginQueryTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryTranSent.setDescription("Total number of Begin(ITU) or Query(ANSI) type transactions sent (Q752/13.2).")
_CgtcapInstBeginQueryWOPermTranRcvd_Type = Counter32
_CgtcapInstBeginQueryWOPermTranRcvd_Object = MibTableColumn
cgtcapInstBeginQueryWOPermTranRcvd = _CgtcapInstBeginQueryWOPermTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 10),
    _CgtcapInstBeginQueryWOPermTranRcvd_Type()
)
cgtcapInstBeginQueryWOPermTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranRcvd.setDescription("Total number of Begin(ITU) or Query(ANSI) Without Permission type transactions received (Q752/13.1).")
_CgtcapInstBeginQueryWOPermTranSent_Type = Counter32
_CgtcapInstBeginQueryWOPermTranSent_Object = MibTableColumn
cgtcapInstBeginQueryWOPermTranSent = _CgtcapInstBeginQueryWOPermTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 11),
    _CgtcapInstBeginQueryWOPermTranSent_Type()
)
cgtcapInstBeginQueryWOPermTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstBeginQueryWOPermTranSent.setDescription("Total number of Begin(ITU) or Query(ANSI) Without Permission type transactions sent (Q752/13.1).")
_CgtcapInstEndResponseTranRcvd_Type = Counter32
_CgtcapInstEndResponseTranRcvd_Object = MibTableColumn
cgtcapInstEndResponseTranRcvd = _CgtcapInstEndResponseTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 12),
    _CgtcapInstEndResponseTranRcvd_Type()
)
cgtcapInstEndResponseTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranRcvd.setDescription("Total number of End(ITU) or Response(ANSI) type transactions received (Q752/13.1).")
_CgtcapInstEndResponseTranSent_Type = Counter32
_CgtcapInstEndResponseTranSent_Object = MibTableColumn
cgtcapInstEndResponseTranSent = _CgtcapInstEndResponseTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 13),
    _CgtcapInstEndResponseTranSent_Type()
)
cgtcapInstEndResponseTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstEndResponseTranSent.setDescription("Total number of End(ITU) or Response(ANSI) type transactions sent (Q752/13.1).")
_CgtcapInstContinueConvTranRcvd_Type = Counter32
_CgtcapInstContinueConvTranRcvd_Object = MibTableColumn
cgtcapInstContinueConvTranRcvd = _CgtcapInstContinueConvTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 14),
    _CgtcapInstContinueConvTranRcvd_Type()
)
cgtcapInstContinueConvTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranRcvd.setDescription("Total number of Continue(ITU) or Conversation(ANSI) type transactions received (Q752/13.1).")
_CgtcapInstContinueConvTranSent_Type = Counter32
_CgtcapInstContinueConvTranSent_Object = MibTableColumn
cgtcapInstContinueConvTranSent = _CgtcapInstContinueConvTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 15),
    _CgtcapInstContinueConvTranSent_Type()
)
cgtcapInstContinueConvTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstContinueConvTranSent.setDescription("Total number of Continue(ITU) or Conversation(ANSI) type transactions Sent (Q752/13.1).")
_CgtcapInstContConvWOPermTranRcvd_Type = Counter32
_CgtcapInstContConvWOPermTranRcvd_Object = MibTableColumn
cgtcapInstContConvWOPermTranRcvd = _CgtcapInstContConvWOPermTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 16),
    _CgtcapInstContConvWOPermTranRcvd_Type()
)
cgtcapInstContConvWOPermTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranRcvd.setDescription("Total number of Continue(ITU) or Conversation(ANSI) Without Permission type transactions received (Q752/13.1).")
_CgtcapInstContConvWOPermTranSent_Type = Counter32
_CgtcapInstContConvWOPermTranSent_Object = MibTableColumn
cgtcapInstContConvWOPermTranSent = _CgtcapInstContConvWOPermTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 17),
    _CgtcapInstContConvWOPermTranSent_Type()
)
cgtcapInstContConvWOPermTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstContConvWOPermTranSent.setDescription("Total number of Continue(ITU) or Conversation(ANSI) Without Permission type transactions Sent (Q752/13.1).")
_CgtcapInstAbortTranRcvd_Type = Counter32
_CgtcapInstAbortTranRcvd_Object = MibTableColumn
cgtcapInstAbortTranRcvd = _CgtcapInstAbortTranRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 18),
    _CgtcapInstAbortTranRcvd_Type()
)
cgtcapInstAbortTranRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranRcvd.setDescription("Total number of Abort type transactions received (Q752/13.1).")
_CgtcapInstAbortTranSent_Type = Counter32
_CgtcapInstAbortTranSent_Object = MibTableColumn
cgtcapInstAbortTranSent = _CgtcapInstAbortTranSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 19),
    _CgtcapInstAbortTranSent_Type()
)
cgtcapInstAbortTranSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranSent.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranSent.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 13.")
if mibBuilder.loadTexts:
    cgtcapInstAbortTranSent.setDescription("Total number of Abort type transactions sent (Q752/13.1).")
_CgtcapInstClass1TCLocalCancelInd_Type = Counter32
_CgtcapInstClass1TCLocalCancelInd_Object = MibTableColumn
cgtcapInstClass1TCLocalCancelInd = _CgtcapInstClass1TCLocalCancelInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 20),
    _CgtcapInstClass1TCLocalCancelInd_Type()
)
cgtcapInstClass1TCLocalCancelInd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstClass1TCLocalCancelInd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstClass1TCLocalCancelInd.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapInstClass1TCLocalCancelInd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14.")
if mibBuilder.loadTexts:
    cgtcapInstClass1TCLocalCancelInd.setDescription("Total number of TC_L_CANCEL indications for Class 1 operations (Q752/14.7).")
_CgtcapInstTotalDiscardsAllReasons_Type = Counter32
_CgtcapInstTotalDiscardsAllReasons_Object = MibTableColumn
cgtcapInstTotalDiscardsAllReasons = _CgtcapInstTotalDiscardsAllReasons_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 21),
    _CgtcapInstTotalDiscardsAllReasons_Type()
)
cgtcapInstTotalDiscardsAllReasons.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalDiscardsAllReasons.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalDiscardsAllReasons.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstTotalDiscardsAllReasons.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14.")
if mibBuilder.loadTexts:
    cgtcapInstTotalDiscardsAllReasons.setDescription("Total number of TCAP messages discarded for all reasons. This includes END messages with unrecognized TIDs (Q752/14.8).")
_CgtcapInstProviderAbortsRcvd_Type = Counter32
_CgtcapInstProviderAbortsRcvd_Object = MibTableColumn
cgtcapInstProviderAbortsRcvd = _CgtcapInstProviderAbortsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 22),
    _CgtcapInstProviderAbortsRcvd_Type()
)
cgtcapInstProviderAbortsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstProviderAbortsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstProviderAbortsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgtcapInstProviderAbortsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14.")
if mibBuilder.loadTexts:
    cgtcapInstProviderAbortsRcvd.setDescription("Total number of provider aborts received (Q752/14.10).")
_CgtcapInstTotalRejectsRcvd_Type = Counter32
_CgtcapInstTotalRejectsRcvd_Object = MibTableColumn
cgtcapInstTotalRejectsRcvd = _CgtcapInstTotalRejectsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 23),
    _CgtcapInstTotalRejectsRcvd_Type()
)
cgtcapInstTotalRejectsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalRejectsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalRejectsRcvd.setUnits("components")
if mibBuilder.loadTexts:
    cgtcapInstTotalRejectsRcvd.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14.")
if mibBuilder.loadTexts:
    cgtcapInstTotalRejectsRcvd.setDescription("Total number of rejects received in TCAP components for this signalling point (Q752/14.11).")
_CgtcapInstTotalTransactionErr_Type = Counter32
_CgtcapInstTotalTransactionErr_Object = MibTableColumn
cgtcapInstTotalTransactionErr = _CgtcapInstTotalTransactionErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 2, 1, 1, 24),
    _CgtcapInstTotalTransactionErr_Type()
)
cgtcapInstTotalTransactionErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapInstTotalTransactionErr.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapInstTotalTransactionErr.setUnits("occurences")
if mibBuilder.loadTexts:
    cgtcapInstTotalTransactionErr.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14.")
if mibBuilder.loadTexts:
    cgtcapInstTotalTransactionErr.setDescription("Total number of errors detected in transaction portion (Q752/14.12).")
_CgtcapUtil_ObjectIdentity = ObjectIdentity
cgtcapUtil = _CgtcapUtil_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3)
)
_CgtcapUtilTable_Object = MibTable
cgtcapUtilTable = _CgtcapUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cgtcapUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilTable.setDescription("A table that contains the utilization measurements for the TCAP level transactions estimated during every configured cgtcapUtilSampleInterval. This table is provided to allow an NMS to collect the information during a normal poll cycle.")
_CgtcapUtilTableEntry_Object = MibTableRow
cgtcapUtilTableEntry = _CgtcapUtilTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1)
)
cgtcapUtilTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GTCAP-MIB", "cgtcapUtilSlot"),
    (0, "CISCO-ITP-GTCAP-MIB", "cgtcapUser"),
)
if mibBuilder.loadTexts:
    cgtcapUtilTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilTableEntry.setDescription("A collection of entries used to store tcap utilization measurements.")


class _CgtcapUtilSlot_Type(Unsigned32):
    """Custom type cgtcapUtilSlot based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CgtcapUtilSlot_Type.__name__ = "Unsigned32"
_CgtcapUtilSlot_Object = MibTableColumn
cgtcapUtilSlot = _CgtcapUtilSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 1),
    _CgtcapUtilSlot_Type()
)
cgtcapUtilSlot.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgtcapUtilSlot.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilSlot.setDescription("The slot number containing the CPU that is performing TCAP operations.")
_CgtcapUser_Type = CItpTcTCAPUser
_CgtcapUser_Object = MibTableColumn
cgtcapUser = _CgtcapUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 2),
    _CgtcapUser_Type()
)
cgtcapUser.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgtcapUser.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUser.setDescription("The slot number containing the CPU that is performing TCAP operations.")
_CgtcapNewTransInInterval_Type = Gauge32
_CgtcapNewTransInInterval_Object = MibTableColumn
cgtcapNewTransInInterval = _CgtcapNewTransInInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 3),
    _CgtcapNewTransInInterval_Type()
)
cgtcapNewTransInInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapNewTransInInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapNewTransInInterval.setDescription("This counter indicates the number of new transactions during the interval.")
_CgtcapMeanOpenTransIdInInterval_Type = Gauge32
_CgtcapMeanOpenTransIdInInterval_Object = MibTableColumn
cgtcapMeanOpenTransIdInInterval = _CgtcapMeanOpenTransIdInInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 4),
    _CgtcapMeanOpenTransIdInInterval_Type()
)
cgtcapMeanOpenTransIdInInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapMeanOpenTransIdInInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapMeanOpenTransIdInInterval.setDescription("This counter indicates the mean number of open transaction ids during the interval.")
_CgtcapCumulativeMeanDurationOfTran_Type = Gauge32
_CgtcapCumulativeMeanDurationOfTran_Object = MibTableColumn
cgtcapCumulativeMeanDurationOfTran = _CgtcapCumulativeMeanDurationOfTran_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 5),
    _CgtcapCumulativeMeanDurationOfTran_Type()
)
cgtcapCumulativeMeanDurationOfTran.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapCumulativeMeanDurationOfTran.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapCumulativeMeanDurationOfTran.setDescription("This counter indicates the cumulative mean duration of transactions estimated during the interval.")
_CgtcapMaxOpenTransIdInInterval_Type = Gauge32
_CgtcapMaxOpenTransIdInInterval_Object = MibTableColumn
cgtcapMaxOpenTransIdInInterval = _CgtcapMaxOpenTransIdInInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 6),
    _CgtcapMaxOpenTransIdInInterval_Type()
)
cgtcapMaxOpenTransIdInInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapMaxOpenTransIdInInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapMaxOpenTransIdInInterval.setDescription("This counter indicates the maximum number of open transactions ids estimated during the interval.")
_CgtcapUtilEndTimestamp_Type = TimeStamp
_CgtcapUtilEndTimestamp_Object = MibTableColumn
cgtcapUtilEndTimestamp = _CgtcapUtilEndTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 7),
    _CgtcapUtilEndTimestamp_Type()
)
cgtcapUtilEndTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUtilEndTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilEndTimestamp.setDescription("This timestamp indicates when time period ended for this sample.")
_CgtcapUtilPhysicalIndex_Type = EntPhysicalIndexOrZero
_CgtcapUtilPhysicalIndex_Object = MibTableColumn
cgtcapUtilPhysicalIndex = _CgtcapUtilPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 3, 1, 1, 8),
    _CgtcapUtilPhysicalIndex_Type()
)
cgtcapUtilPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUtilPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUtilPhysicalIndex.setDescription("The entPhysicalIndex of the physical entity for which the statistics in this entry are maintained. The physical entity can be a CPU chip, a group of CPUs, a CPU card etc. The exact type of this entity is described by its entPhysicalVendorType value. If the CPU statistics in this entry correspond to more than one physical entity (or to no physical entity), or if the entPhysicalTable is not supported on the SNMP agent, the value of this object must be zero.")
_CgtcapPrErrTranRcvd_ObjectIdentity = ObjectIdentity
cgtcapPrErrTranRcvd = _CgtcapPrErrTranRcvd_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4)
)
_CgtcapProtoTranRcvdErrorsTable_Object = MibTable
cgtcapProtoTranRcvdErrorsTable = _CgtcapProtoTranRcvdErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgtcapProtoTranRcvdErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoTranRcvdErrorsTable.setDescription("Total number of protocol errors received in transaction portion - abort received with different P-abort cause.")
_CgtcapProtoTranRcvdErrorsTableEntry_Object = MibTableRow
cgtcapProtoTranRcvdErrorsTableEntry = _CgtcapProtoTranRcvdErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1)
)
cgtcapProtoTranRcvdErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgtcapProtoTranRcvdErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoTranRcvdErrorsTableEntry.setDescription("Measurements are available per instance.")
_CgtcapPrTranAbrtRcvdUnrecogMsgType_Type = Counter32
_CgtcapPrTranAbrtRcvdUnrecogMsgType_Object = MibTableColumn
cgtcapPrTranAbrtRcvdUnrecogMsgType = _CgtcapPrTranAbrtRcvdUnrecogMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1, 1),
    _CgtcapPrTranAbrtRcvdUnrecogMsgType_Type()
)
cgtcapPrTranAbrtRcvdUnrecogMsgType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogMsgType.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogMsgType.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.1. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogMsgType.setDescription("Total number of protocol errors received in transaction portion - abort received with P-abort cause of unrecognized message type (Q752/14.1).")
_CgtcapPrTranAbrtRcvdIncorrectTP_Type = Counter32
_CgtcapPrTranAbrtRcvdIncorrectTP_Object = MibTableColumn
cgtcapPrTranAbrtRcvdIncorrectTP = _CgtcapPrTranAbrtRcvdIncorrectTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1, 2),
    _CgtcapPrTranAbrtRcvdIncorrectTP_Type()
)
cgtcapPrTranAbrtRcvdIncorrectTP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdIncorrectTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdIncorrectTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdIncorrectTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.1. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdIncorrectTP.setDescription("Total number of protocol errors received in transaction portion - abort received with P-abort cause of incorrect TP (Q752/14.1).")
_CgtcapPrTranAbrtRcvdBadFmtTP_Type = Counter32
_CgtcapPrTranAbrtRcvdBadFmtTP_Object = MibTableColumn
cgtcapPrTranAbrtRcvdBadFmtTP = _CgtcapPrTranAbrtRcvdBadFmtTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1, 3),
    _CgtcapPrTranAbrtRcvdBadFmtTP_Type()
)
cgtcapPrTranAbrtRcvdBadFmtTP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdBadFmtTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdBadFmtTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdBadFmtTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.1. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdBadFmtTP.setDescription("Total number of protocol errors received in transaction portion - abort received with P-abort cause of badly formatted TP (Q752/14.1).")
_CgtcapPrTranAbrtRcvdUnrecogTID_Type = Counter32
_CgtcapPrTranAbrtRcvdUnrecogTID_Object = MibTableColumn
cgtcapPrTranAbrtRcvdUnrecogTID = _CgtcapPrTranAbrtRcvdUnrecogTID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1, 4),
    _CgtcapPrTranAbrtRcvdUnrecogTID_Type()
)
cgtcapPrTranAbrtRcvdUnrecogTID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogTID.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogTID.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogTID.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.1. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdUnrecogTID.setDescription("Total number of protocol errors received in transaction portion - abort received with P-abort cause of unrecognized TID (Q752/14.1).")
_CgtcapPrTranAbrtRcvdResrcLimit_Type = Counter32
_CgtcapPrTranAbrtRcvdResrcLimit_Object = MibTableColumn
cgtcapPrTranAbrtRcvdResrcLimit = _CgtcapPrTranAbrtRcvdResrcLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 4, 1, 1, 5),
    _CgtcapPrTranAbrtRcvdResrcLimit_Type()
)
cgtcapPrTranAbrtRcvdResrcLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdResrcLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdResrcLimit.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdResrcLimit.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.1. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtRcvdResrcLimit.setDescription("Total number of protocol errors received in transaction portion - abort received with P-abort cause of resource limitation (Q752/14.1).")
_CgtcapPrErrTranSent_ObjectIdentity = ObjectIdentity
cgtcapPrErrTranSent = _CgtcapPrErrTranSent_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5)
)
_CgtcapProtoTranSentErrorsTable_Object = MibTable
cgtcapProtoTranSentErrorsTable = _CgtcapProtoTranSentErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cgtcapProtoTranSentErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoTranSentErrorsTable.setDescription("Total number of protocol errors sent in transaction portion - abort sent with different P-abort cause.")
_CgtcapProtoTranSentErrorsTableEntry_Object = MibTableRow
cgtcapProtoTranSentErrorsTableEntry = _CgtcapProtoTranSentErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1)
)
cgtcapProtoTranSentErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GTCAP-MIB", "cgtcapUser"),
)
if mibBuilder.loadTexts:
    cgtcapProtoTranSentErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoTranSentErrorsTableEntry.setDescription("Measurements are available per instance and TCAP user.")
_CgtcapPrTranAbrtSentUnrecogMsgType_Type = Counter32
_CgtcapPrTranAbrtSentUnrecogMsgType_Object = MibTableColumn
cgtcapPrTranAbrtSentUnrecogMsgType = _CgtcapPrTranAbrtSentUnrecogMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1, 1),
    _CgtcapPrTranAbrtSentUnrecogMsgType_Type()
)
cgtcapPrTranAbrtSentUnrecogMsgType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogMsgType.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogMsgType.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogMsgType.setDescription("Total number of protocol errors sent in transaction portion - abort sent with P-abort cause of unrecognized message type (Q752/14.4).")
_CgtcapPrTranAbrtSentIncorrectTP_Type = Counter32
_CgtcapPrTranAbrtSentIncorrectTP_Object = MibTableColumn
cgtcapPrTranAbrtSentIncorrectTP = _CgtcapPrTranAbrtSentIncorrectTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1, 2),
    _CgtcapPrTranAbrtSentIncorrectTP_Type()
)
cgtcapPrTranAbrtSentIncorrectTP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentIncorrectTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentIncorrectTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentIncorrectTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentIncorrectTP.setDescription("Total number of protocol errors sent in transaction portion - abort sent with P-abort cause of incorrect TP (Q752/14.4).")
_CgtcapPrTranAbrtSentBadFmtTP_Type = Counter32
_CgtcapPrTranAbrtSentBadFmtTP_Object = MibTableColumn
cgtcapPrTranAbrtSentBadFmtTP = _CgtcapPrTranAbrtSentBadFmtTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1, 3),
    _CgtcapPrTranAbrtSentBadFmtTP_Type()
)
cgtcapPrTranAbrtSentBadFmtTP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentBadFmtTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentBadFmtTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentBadFmtTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentBadFmtTP.setDescription("Total number of protocol errors sent in transaction portion - abort sent with P-abort cause of badly formatted TP (Q752/14.4).")
_CgtcapPrTranAbrtSentUnrecogTID_Type = Counter32
_CgtcapPrTranAbrtSentUnrecogTID_Object = MibTableColumn
cgtcapPrTranAbrtSentUnrecogTID = _CgtcapPrTranAbrtSentUnrecogTID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1, 4),
    _CgtcapPrTranAbrtSentUnrecogTID_Type()
)
cgtcapPrTranAbrtSentUnrecogTID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogTID.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogTID.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogTID.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentUnrecogTID.setDescription("Total number of protocol errors sent in transaction portion - abort sent with P-abort cause of unrecognized TID (Q752/14.4).")
_CgtcapPrTranAbrtSentResrcLimit_Type = Counter32
_CgtcapPrTranAbrtSentResrcLimit_Object = MibTableColumn
cgtcapPrTranAbrtSentResrcLimit = _CgtcapPrTranAbrtSentResrcLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 5, 1, 1, 5),
    _CgtcapPrTranAbrtSentResrcLimit_Type()
)
cgtcapPrTranAbrtSentResrcLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentResrcLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentResrcLimit.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentResrcLimit.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrTranAbrtSentResrcLimit.setDescription("Total number of protocol errors sent in transaction portion - abort sent with P-abort cause of resource limitation (Q752/14.4).")
_CgtcapPrErrComp_ObjectIdentity = ObjectIdentity
cgtcapPrErrComp = _CgtcapPrErrComp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6)
)
_CgtcapProtoCompErrorsTable_Object = MibTable
cgtcapProtoCompErrorsTable = _CgtcapProtoCompErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgtcapProtoCompErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoCompErrorsTable.setDescription("Total number of protocol errors sent and received in component portion - reject sent and received with different problem codes.")
_CgtcapProtoCompErrorsTableEntry_Object = MibTableRow
cgtcapProtoCompErrorsTableEntry = _CgtcapProtoCompErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1)
)
cgtcapProtoCompErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgtcapProtoCompErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapProtoCompErrorsTableEntry.setDescription("Measurements are available per instance.")
_CgtcapPrCompRjctRcvdUnrecogCompGP_Type = Counter32
_CgtcapPrCompRjctRcvdUnrecogCompGP_Object = MibTableColumn
cgtcapPrCompRjctRcvdUnrecogCompGP = _CgtcapPrCompRjctRcvdUnrecogCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 1),
    _CgtcapPrCompRjctRcvdUnrecogCompGP_Type()
)
cgtcapPrCompRjctRcvdUnrecogCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogCompGP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of unrecognized component - general problem (Q752/14.2).")
_CgtcapPrCompRjctSentUnrecogCompGP_Type = Counter32
_CgtcapPrCompRjctSentUnrecogCompGP_Object = MibTableColumn
cgtcapPrCompRjctSentUnrecogCompGP = _CgtcapPrCompRjctSentUnrecogCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 2),
    _CgtcapPrCompRjctSentUnrecogCompGP_Type()
)
cgtcapPrCompRjctSentUnrecogCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogCompGP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of unrecognized component - general problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdMistypedCompGP_Type = Counter32
_CgtcapPrCompRjctRcvdMistypedCompGP_Object = MibTableColumn
cgtcapPrCompRjctRcvdMistypedCompGP = _CgtcapPrCompRjctRcvdMistypedCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 3),
    _CgtcapPrCompRjctRcvdMistypedCompGP_Type()
)
cgtcapPrCompRjctRcvdMistypedCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdMistypedCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdMistypedCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdMistypedCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdMistypedCompGP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of mistyped component - general problem (Q752/14.2).")
_CgtcapPrCompRjctSentMistypedCompGP_Type = Counter32
_CgtcapPrCompRjctSentMistypedCompGP_Object = MibTableColumn
cgtcapPrCompRjctSentMistypedCompGP = _CgtcapPrCompRjctSentMistypedCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 4),
    _CgtcapPrCompRjctSentMistypedCompGP_Type()
)
cgtcapPrCompRjctSentMistypedCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentMistypedCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentMistypedCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentMistypedCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentMistypedCompGP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of mistyped component - general problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdBadStructCompGP_Type = Counter32
_CgtcapPrCompRjctRcvdBadStructCompGP_Object = MibTableColumn
cgtcapPrCompRjctRcvdBadStructCompGP = _CgtcapPrCompRjctRcvdBadStructCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 5),
    _CgtcapPrCompRjctRcvdBadStructCompGP_Type()
)
cgtcapPrCompRjctRcvdBadStructCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdBadStructCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdBadStructCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdBadStructCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdBadStructCompGP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of badly structured component - general problem (Q752/14.2).")
_CgtcapPrCompRjctSentBadStructCompGP_Type = Counter32
_CgtcapPrCompRjctSentBadStructCompGP_Object = MibTableColumn
cgtcapPrCompRjctSentBadStructCompGP = _CgtcapPrCompRjctSentBadStructCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 6),
    _CgtcapPrCompRjctSentBadStructCompGP_Type()
)
cgtcapPrCompRjctSentBadStructCompGP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentBadStructCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentBadStructCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentBadStructCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentBadStructCompGP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of badly structured component - general problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdUnrecogLinkedIdIP_Type = Counter32
_CgtcapPrCompRjctRcvdUnrecogLinkedIdIP_Object = MibTableColumn
cgtcapPrCompRjctRcvdUnrecogLinkedIdIP = _CgtcapPrCompRjctRcvdUnrecogLinkedIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 7),
    _CgtcapPrCompRjctRcvdUnrecogLinkedIdIP_Type()
)
cgtcapPrCompRjctRcvdUnrecogLinkedIdIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogLinkedIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogLinkedIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogLinkedIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogLinkedIdIP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of unrecognized linked id - invoke problem (Q752/14.2).")
_CgtcapPrCompRjctSentUnrecogLinkedIdIP_Type = Counter32
_CgtcapPrCompRjctSentUnrecogLinkedIdIP_Object = MibTableColumn
cgtcapPrCompRjctSentUnrecogLinkedIdIP = _CgtcapPrCompRjctSentUnrecogLinkedIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 8),
    _CgtcapPrCompRjctSentUnrecogLinkedIdIP_Type()
)
cgtcapPrCompRjctSentUnrecogLinkedIdIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogLinkedIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogLinkedIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogLinkedIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogLinkedIdIP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of unrecognized linked id - invoke problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdUnrecogInvIdRRP_Type = Counter32
_CgtcapPrCompRjctRcvdUnrecogInvIdRRP_Object = MibTableColumn
cgtcapPrCompRjctRcvdUnrecogInvIdRRP = _CgtcapPrCompRjctRcvdUnrecogInvIdRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 9),
    _CgtcapPrCompRjctRcvdUnrecogInvIdRRP_Type()
)
cgtcapPrCompRjctRcvdUnrecogInvIdRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdRRP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of unrecognized invoke id - return result problem (Q752/14.2).")
_CgtcapPrCompRjctSentUnrecogInvIdRRP_Type = Counter32
_CgtcapPrCompRjctSentUnrecogInvIdRRP_Object = MibTableColumn
cgtcapPrCompRjctSentUnrecogInvIdRRP = _CgtcapPrCompRjctSentUnrecogInvIdRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 10),
    _CgtcapPrCompRjctSentUnrecogInvIdRRP_Type()
)
cgtcapPrCompRjctSentUnrecogInvIdRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdRRP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of unrecognized invoke id - return result problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdRetRsltUnexpRRP_Type = Counter32
_CgtcapPrCompRjctRcvdRetRsltUnexpRRP_Object = MibTableColumn
cgtcapPrCompRjctRcvdRetRsltUnexpRRP = _CgtcapPrCompRjctRcvdRetRsltUnexpRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 11),
    _CgtcapPrCompRjctRcvdRetRsltUnexpRRP_Type()
)
cgtcapPrCompRjctRcvdRetRsltUnexpRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdRetRsltUnexpRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdRetRsltUnexpRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdRetRsltUnexpRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdRetRsltUnexpRRP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of return result unexpected - return result problem (Q752/14.2).")
_CgtcapPrCompRjctSentRetRsltUnexpRRP_Type = Counter32
_CgtcapPrCompRjctSentRetRsltUnexpRRP_Object = MibTableColumn
cgtcapPrCompRjctSentRetRsltUnexpRRP = _CgtcapPrCompRjctSentRetRsltUnexpRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 12),
    _CgtcapPrCompRjctSentRetRsltUnexpRRP_Type()
)
cgtcapPrCompRjctSentRetRsltUnexpRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentRetRsltUnexpRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentRetRsltUnexpRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentRetRsltUnexpRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentRetRsltUnexpRRP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of return result unexpected - return result problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdUnrecogInvIdREP_Type = Counter32
_CgtcapPrCompRjctRcvdUnrecogInvIdREP_Object = MibTableColumn
cgtcapPrCompRjctRcvdUnrecogInvIdREP = _CgtcapPrCompRjctRcvdUnrecogInvIdREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 13),
    _CgtcapPrCompRjctRcvdUnrecogInvIdREP_Type()
)
cgtcapPrCompRjctRcvdUnrecogInvIdREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnrecogInvIdREP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of unrecognized invoke id - return error problem (Q752/14.2).")
_CgtcapPrCompRjctSentUnrecogInvIdREP_Type = Counter32
_CgtcapPrCompRjctSentUnrecogInvIdREP_Object = MibTableColumn
cgtcapPrCompRjctSentUnrecogInvIdREP = _CgtcapPrCompRjctSentUnrecogInvIdREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 14),
    _CgtcapPrCompRjctSentUnrecogInvIdREP_Type()
)
cgtcapPrCompRjctSentUnrecogInvIdREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnrecogInvIdREP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of unrecognized invoke id - return error problem (Q752/14.5).")
_CgtcapPrCompRjctRcvdUnexpRetErrREP_Type = Counter32
_CgtcapPrCompRjctRcvdUnexpRetErrREP_Object = MibTableColumn
cgtcapPrCompRjctRcvdUnexpRetErrREP = _CgtcapPrCompRjctRcvdUnexpRetErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 15),
    _CgtcapPrCompRjctRcvdUnexpRetErrREP_Type()
)
cgtcapPrCompRjctRcvdUnexpRetErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnexpRetErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnexpRetErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnexpRetErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctRcvdUnexpRetErrREP.setDescription("Total number of protocol errors received in component portion - reject received with a problem code of return error unexpected - return error problem (Q752/14.2).")
_CgtcapPrCompRjctSentUnexpRetErrREP_Type = Counter32
_CgtcapPrCompRjctSentUnexpRetErrREP_Object = MibTableColumn
cgtcapPrCompRjctSentUnexpRetErrREP = _CgtcapPrCompRjctSentUnexpRetErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 6, 1, 1, 16),
    _CgtcapPrCompRjctSentUnexpRetErrREP_Type()
)
cgtcapPrCompRjctSentUnexpRetErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnexpRetErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnexpRetErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnexpRetErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapPrCompRjctSentUnexpRetErrREP.setDescription("Total number of protocol errors sent in component portion - reject sent with a problem code of return error unexpected - return error problem (Q752/14.5).")
_CgtcapUsrErrRcvd_ObjectIdentity = ObjectIdentity
cgtcapUsrErrRcvd = _CgtcapUsrErrRcvd_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7)
)
_CgtcapUsrRjctRcvdErrorsTable_Object = MibTable
cgtcapUsrRjctRcvdErrorsTable = _CgtcapUsrRjctRcvdErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdErrorsTable.setDescription("Total number of TCAP user generated problems - reject received due to different component problems.")
_CgtcapUsrRjctRcvdErrorsTableEntry_Object = MibTableRow
cgtcapUsrRjctRcvdErrorsTableEntry = _CgtcapUsrRjctRcvdErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1)
)
cgtcapUsrRjctRcvdErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdErrorsTableEntry.setDescription("Measurements are available per instance.")
_CgtcapUsrRjctRcvdDupInvIdIP_Type = Counter32
_CgtcapUsrRjctRcvdDupInvIdIP_Object = MibTableColumn
cgtcapUsrRjctRcvdDupInvIdIP = _CgtcapUsrRjctRcvdDupInvIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 1),
    _CgtcapUsrRjctRcvdDupInvIdIP_Type()
)
cgtcapUsrRjctRcvdDupInvIdIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdDupInvIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdDupInvIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdDupInvIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdDupInvIdIP.setDescription("Total number of TC user generated problems - reject received - duplicate invoke id - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdUnrecogOpIP_Type = Counter32
_CgtcapUsrRjctRcvdUnrecogOpIP_Object = MibTableColumn
cgtcapUsrRjctRcvdUnrecogOpIP = _CgtcapUsrRjctRcvdUnrecogOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 2),
    _CgtcapUsrRjctRcvdUnrecogOpIP_Type()
)
cgtcapUsrRjctRcvdUnrecogOpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogOpIP.setDescription("Total number of TC user generated problems - reject received - unrecognized operation - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdMistypedParamIP_Type = Counter32
_CgtcapUsrRjctRcvdMistypedParamIP_Object = MibTableColumn
cgtcapUsrRjctRcvdMistypedParamIP = _CgtcapUsrRjctRcvdMistypedParamIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 3),
    _CgtcapUsrRjctRcvdMistypedParamIP_Type()
)
cgtcapUsrRjctRcvdMistypedParamIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamIP.setDescription("Total number of TC user generated problems - reject received - mistyped parameter - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdResourceLimitIP_Type = Counter32
_CgtcapUsrRjctRcvdResourceLimitIP_Object = MibTableColumn
cgtcapUsrRjctRcvdResourceLimitIP = _CgtcapUsrRjctRcvdResourceLimitIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 4),
    _CgtcapUsrRjctRcvdResourceLimitIP_Type()
)
cgtcapUsrRjctRcvdResourceLimitIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdResourceLimitIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdResourceLimitIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdResourceLimitIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdResourceLimitIP.setDescription("Total number of TC user generated problems - reject received - resource limitation - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdInitReleaseIP_Type = Counter32
_CgtcapUsrRjctRcvdInitReleaseIP_Object = MibTableColumn
cgtcapUsrRjctRcvdInitReleaseIP = _CgtcapUsrRjctRcvdInitReleaseIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 5),
    _CgtcapUsrRjctRcvdInitReleaseIP_Type()
)
cgtcapUsrRjctRcvdInitReleaseIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdInitReleaseIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdInitReleaseIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdInitReleaseIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdInitReleaseIP.setDescription("Total number of TC user generated problems - reject received - initiating release - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdLinkedRespUnexpIP_Type = Counter32
_CgtcapUsrRjctRcvdLinkedRespUnexpIP_Object = MibTableColumn
cgtcapUsrRjctRcvdLinkedRespUnexpIP = _CgtcapUsrRjctRcvdLinkedRespUnexpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 6),
    _CgtcapUsrRjctRcvdLinkedRespUnexpIP_Type()
)
cgtcapUsrRjctRcvdLinkedRespUnexpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdLinkedRespUnexpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdLinkedRespUnexpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdLinkedRespUnexpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdLinkedRespUnexpIP.setDescription("Total number of TC user generated problems - reject received - linked response unexecpted - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdUnexpLinkedOpIP_Type = Counter32
_CgtcapUsrRjctRcvdUnexpLinkedOpIP_Object = MibTableColumn
cgtcapUsrRjctRcvdUnexpLinkedOpIP = _CgtcapUsrRjctRcvdUnexpLinkedOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 7),
    _CgtcapUsrRjctRcvdUnexpLinkedOpIP_Type()
)
cgtcapUsrRjctRcvdUnexpLinkedOpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpLinkedOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpLinkedOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpLinkedOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpLinkedOpIP.setDescription("Total number of TC user generated problems - reject received - unexpected linked operation - invoke problem (Q752/14.3).")
_CgtcapUsrRjctRcvdUnrecogErrREP_Type = Counter32
_CgtcapUsrRjctRcvdUnrecogErrREP_Object = MibTableColumn
cgtcapUsrRjctRcvdUnrecogErrREP = _CgtcapUsrRjctRcvdUnrecogErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 8),
    _CgtcapUsrRjctRcvdUnrecogErrREP_Type()
)
cgtcapUsrRjctRcvdUnrecogErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnrecogErrREP.setDescription("Total number of TC user generated problems - reject received - unrecognized error - return error problem (Q752/14.3).")
_CgtcapUsrRjctRcvdUnexpErrREP_Type = Counter32
_CgtcapUsrRjctRcvdUnexpErrREP_Object = MibTableColumn
cgtcapUsrRjctRcvdUnexpErrREP = _CgtcapUsrRjctRcvdUnexpErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 9),
    _CgtcapUsrRjctRcvdUnexpErrREP_Type()
)
cgtcapUsrRjctRcvdUnexpErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdUnexpErrREP.setDescription("Total number of TC user generated problems - reject received - unexpected error - return error problem (Q752/14.3).")
_CgtcapUsrRjctRcvdMistypedParamRRP_Type = Counter32
_CgtcapUsrRjctRcvdMistypedParamRRP_Object = MibTableColumn
cgtcapUsrRjctRcvdMistypedParamRRP = _CgtcapUsrRjctRcvdMistypedParamRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 10),
    _CgtcapUsrRjctRcvdMistypedParamRRP_Type()
)
cgtcapUsrRjctRcvdMistypedParamRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamRRP.setDescription("Total number of TC user generated problems - reject received - mistyped parameter - return result problem (Q752/14.3).")
_CgtcapUsrRjctRcvdMistypedParamREP_Type = Counter32
_CgtcapUsrRjctRcvdMistypedParamREP_Object = MibTableColumn
cgtcapUsrRjctRcvdMistypedParamREP = _CgtcapUsrRjctRcvdMistypedParamREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 7, 1, 1, 11),
    _CgtcapUsrRjctRcvdMistypedParamREP_Type()
)
cgtcapUsrRjctRcvdMistypedParamREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.3. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctRcvdMistypedParamREP.setDescription("Total number of TC user generated problems - reject received - mistyped parameter - return error problem (Q752/14.3).")
_CgtcapUsrErrSent_ObjectIdentity = ObjectIdentity
cgtcapUsrErrSent = _CgtcapUsrErrSent_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8)
)
_CgtcapUsrRjctSentErrorsTable_Object = MibTable
cgtcapUsrRjctSentErrorsTable = _CgtcapUsrRjctSentErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentErrorsTable.setDescription("Total number of TCAP user generated problems - reject sent due to different component problems.")
_CgtcapUsrRjctSentErrorsTableEntry_Object = MibTableRow
cgtcapUsrRjctSentErrorsTableEntry = _CgtcapUsrRjctSentErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1)
)
cgtcapUsrRjctSentErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GTCAP-MIB", "cgtcapUser"),
)
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentErrorsTableEntry.setDescription("Measurements are available per instance and TCAP user.")
_CgtcapUsrRjctSentDupInvIdIP_Type = Counter32
_CgtcapUsrRjctSentDupInvIdIP_Object = MibTableColumn
cgtcapUsrRjctSentDupInvIdIP = _CgtcapUsrRjctSentDupInvIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 1),
    _CgtcapUsrRjctSentDupInvIdIP_Type()
)
cgtcapUsrRjctSentDupInvIdIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentDupInvIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentDupInvIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentDupInvIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentDupInvIdIP.setDescription("Total number of TC user generated problems - reject sent - duplicate invoke id - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentUnrecogOpIP_Type = Counter32
_CgtcapUsrRjctSentUnrecogOpIP_Object = MibTableColumn
cgtcapUsrRjctSentUnrecogOpIP = _CgtcapUsrRjctSentUnrecogOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 2),
    _CgtcapUsrRjctSentUnrecogOpIP_Type()
)
cgtcapUsrRjctSentUnrecogOpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogOpIP.setDescription("Total number of TC user generated problems - reject sent - unrecognized operation - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentMistypedParamIP_Type = Counter32
_CgtcapUsrRjctSentMistypedParamIP_Object = MibTableColumn
cgtcapUsrRjctSentMistypedParamIP = _CgtcapUsrRjctSentMistypedParamIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 3),
    _CgtcapUsrRjctSentMistypedParamIP_Type()
)
cgtcapUsrRjctSentMistypedParamIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamIP.setDescription("Total number of TC user generated problems - reject sent - mistyped parameter - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentResourceLimitIP_Type = Counter32
_CgtcapUsrRjctSentResourceLimitIP_Object = MibTableColumn
cgtcapUsrRjctSentResourceLimitIP = _CgtcapUsrRjctSentResourceLimitIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 4),
    _CgtcapUsrRjctSentResourceLimitIP_Type()
)
cgtcapUsrRjctSentResourceLimitIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentResourceLimitIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentResourceLimitIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentResourceLimitIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentResourceLimitIP.setDescription("Total number of TC user generated problems - reject sent - resource limitation - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentInitReleaseIP_Type = Counter32
_CgtcapUsrRjctSentInitReleaseIP_Object = MibTableColumn
cgtcapUsrRjctSentInitReleaseIP = _CgtcapUsrRjctSentInitReleaseIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 5),
    _CgtcapUsrRjctSentInitReleaseIP_Type()
)
cgtcapUsrRjctSentInitReleaseIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentInitReleaseIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentInitReleaseIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentInitReleaseIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentInitReleaseIP.setDescription("Total number of TC user generated problems - reject sent - initiating release - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentLinkedRespUnexpIP_Type = Counter32
_CgtcapUsrRjctSentLinkedRespUnexpIP_Object = MibTableColumn
cgtcapUsrRjctSentLinkedRespUnexpIP = _CgtcapUsrRjctSentLinkedRespUnexpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 6),
    _CgtcapUsrRjctSentLinkedRespUnexpIP_Type()
)
cgtcapUsrRjctSentLinkedRespUnexpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentLinkedRespUnexpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentLinkedRespUnexpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentLinkedRespUnexpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentLinkedRespUnexpIP.setDescription("Total number of TC user generated problems - reject sent - linked response unexecpted - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentUnexpLinkedOpIP_Type = Counter32
_CgtcapUsrRjctSentUnexpLinkedOpIP_Object = MibTableColumn
cgtcapUsrRjctSentUnexpLinkedOpIP = _CgtcapUsrRjctSentUnexpLinkedOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 7),
    _CgtcapUsrRjctSentUnexpLinkedOpIP_Type()
)
cgtcapUsrRjctSentUnexpLinkedOpIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpLinkedOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpLinkedOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpLinkedOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpLinkedOpIP.setDescription("Total number of TC user generated problems - reject sent - unexpected linked operation - invoke problem (Q752/14.6).")
_CgtcapUsrRjctSentUnrecogErrREP_Type = Counter32
_CgtcapUsrRjctSentUnrecogErrREP_Object = MibTableColumn
cgtcapUsrRjctSentUnrecogErrREP = _CgtcapUsrRjctSentUnrecogErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 8),
    _CgtcapUsrRjctSentUnrecogErrREP_Type()
)
cgtcapUsrRjctSentUnrecogErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnrecogErrREP.setDescription("Total number of TC user generated problems - reject sent - unrecognized error - return error problem (Q752/14.6).")
_CgtcapUsrRjctSentUnexpErrREP_Type = Counter32
_CgtcapUsrRjctSentUnexpErrREP_Object = MibTableColumn
cgtcapUsrRjctSentUnexpErrREP = _CgtcapUsrRjctSentUnexpErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 9),
    _CgtcapUsrRjctSentUnexpErrREP_Type()
)
cgtcapUsrRjctSentUnexpErrREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentUnexpErrREP.setDescription("Total number of TC user generated problems - reject received - unexpected error - return error problem (Q752/14.6).")
_CgtcapUsrRjctSentMistypedParamRRP_Type = Counter32
_CgtcapUsrRjctSentMistypedParamRRP_Object = MibTableColumn
cgtcapUsrRjctSentMistypedParamRRP = _CgtcapUsrRjctSentMistypedParamRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 10),
    _CgtcapUsrRjctSentMistypedParamRRP_Type()
)
cgtcapUsrRjctSentMistypedParamRRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamRRP.setDescription("Total number of TC user generated problems - reject received - mistyped parameter - return result problem (Q752/14.6).")
_CgtcapUsrRjctSentMistypedParamREP_Type = Counter32
_CgtcapUsrRjctSentMistypedParamREP_Object = MibTableColumn
cgtcapUsrRjctSentMistypedParamREP = _CgtcapUsrRjctSentMistypedParamREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 8, 1, 1, 11),
    _CgtcapUsrRjctSentMistypedParamREP_Type()
)
cgtcapUsrRjctSentMistypedParamREP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapUsrRjctSentMistypedParamREP.setDescription("Total number of TC user generated problems - reject received - mistyped parameter - return error problem (Q752/14.6).")
_CgtcapNotifInfo_ObjectIdentity = ObjectIdentity
cgtcapNotifInfo = _CgtcapNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9)
)
_CgtcapNotifIntervalDuration_Type = Unsigned32
_CgtcapNotifIntervalDuration_Object = MibScalar
cgtcapNotifIntervalDuration = _CgtcapNotifIntervalDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 1),
    _CgtcapNotifIntervalDuration_Type()
)
cgtcapNotifIntervalDuration.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapNotifIntervalDuration.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapNotifIntervalDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cgtcapNotifIntervalDuration.setDescription("Duration elapsed since the start of the cgtcapNotifWindowTime interval. This duration value can range from 0 upto cgtcapNotifWindowTime. For the notifications generated at the end of the interval, this value will be equal to cgtcapNotifWindowTime.")
_CgtcapIntervalActiveTranExceeds_Type = Unsigned32
_CgtcapIntervalActiveTranExceeds_Object = MibScalar
cgtcapIntervalActiveTranExceeds = _CgtcapIntervalActiveTranExceeds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 2),
    _CgtcapIntervalActiveTranExceeds_Type()
)
cgtcapIntervalActiveTranExceeds.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntervalActiveTranExceeds.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntervalActiveTranExceeds.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntervalActiveTranExceeds.setDescription("Number of times during which the number of open transactions exceeded the Signalling point threshold during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapTCUser_Type = CItpTcTCAPUser
_CgtcapTCUser_Object = MibScalar
cgtcapTCUser = _CgtcapTCUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 3),
    _CgtcapTCUser_Type()
)
cgtcapTCUser.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapTCUser.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapTCUser.setDescription("TCAP user information for the notification.")
_CgtcapIntTranAbrtUnrecogMsgType_Type = Counter32
_CgtcapIntTranAbrtUnrecogMsgType_Object = MibScalar
cgtcapIntTranAbrtUnrecogMsgType = _CgtcapIntTranAbrtUnrecogMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 4),
    _CgtcapIntTranAbrtUnrecogMsgType_Type()
)
cgtcapIntTranAbrtUnrecogMsgType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogMsgType.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogMsgType.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.1 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogMsgType.setDescription("Number of protocol errors in transaction portion - aborts with P-abort cause of unrecognized message type (Q752/14.1 & 14.4) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntTranAbrtIncorrectTP_Type = Unsigned32
_CgtcapIntTranAbrtIncorrectTP_Object = MibScalar
cgtcapIntTranAbrtIncorrectTP = _CgtcapIntTranAbrtIncorrectTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 5),
    _CgtcapIntTranAbrtIncorrectTP_Type()
)
cgtcapIntTranAbrtIncorrectTP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtIncorrectTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtIncorrectTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtIncorrectTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.1 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtIncorrectTP.setDescription("Number of protocol errors in transaction portion - aborts with P-abort cause of incorrect TP (Q752/14.1 & 14.4) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntTranAbrtBadFmtTP_Type = Unsigned32
_CgtcapIntTranAbrtBadFmtTP_Object = MibScalar
cgtcapIntTranAbrtBadFmtTP = _CgtcapIntTranAbrtBadFmtTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 6),
    _CgtcapIntTranAbrtBadFmtTP_Type()
)
cgtcapIntTranAbrtBadFmtTP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtBadFmtTP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtBadFmtTP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtBadFmtTP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.1 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtBadFmtTP.setDescription("Number of protocol errors in transaction portion - aborts with P-abort cause of badly formatted TP (Q752/14.1 & 14.4) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntTranAbrtUnrecogTID_Type = Unsigned32
_CgtcapIntTranAbrtUnrecogTID_Object = MibScalar
cgtcapIntTranAbrtUnrecogTID = _CgtcapIntTranAbrtUnrecogTID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 7),
    _CgtcapIntTranAbrtUnrecogTID_Type()
)
cgtcapIntTranAbrtUnrecogTID.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogTID.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogTID.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogTID.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.1 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtUnrecogTID.setDescription("Number of protocol errors in transaction portion - aborts with P-abort cause of unrecognized TID (Q752/14.1 & 14.4) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntTranAbrtResrcLimit_Type = Unsigned32
_CgtcapIntTranAbrtResrcLimit_Object = MibScalar
cgtcapIntTranAbrtResrcLimit = _CgtcapIntTranAbrtResrcLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 8),
    _CgtcapIntTranAbrtResrcLimit_Type()
)
cgtcapIntTranAbrtResrcLimit.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtResrcLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtResrcLimit.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtResrcLimit.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.1 and Table A.4. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntTranAbrtResrcLimit.setDescription("Number of protocol errors in transaction portion - aborts with P-abort cause of resource limitation (Q752/14.1 & 14.4) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctUnrecogCompGP_Type = Unsigned32
_CgtcapIntCompRjctUnrecogCompGP_Object = MibScalar
cgtcapIntCompRjctUnrecogCompGP = _CgtcapIntCompRjctUnrecogCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 9),
    _CgtcapIntCompRjctUnrecogCompGP_Type()
)
cgtcapIntCompRjctUnrecogCompGP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogCompGP.setDescription("Number of protocol errors in component portion - rejects with a problem code of unrecognized component - general problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctMistypedCompGP_Type = Unsigned32
_CgtcapIntCompRjctMistypedCompGP_Object = MibScalar
cgtcapIntCompRjctMistypedCompGP = _CgtcapIntCompRjctMistypedCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 10),
    _CgtcapIntCompRjctMistypedCompGP_Type()
)
cgtcapIntCompRjctMistypedCompGP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctMistypedCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctMistypedCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctMistypedCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctMistypedCompGP.setDescription("Number of protocol errors in component portion - rejects with a problem code of mistyped component - general problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctBadStructCompGP_Type = Unsigned32
_CgtcapIntCompRjctBadStructCompGP_Object = MibScalar
cgtcapIntCompRjctBadStructCompGP = _CgtcapIntCompRjctBadStructCompGP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 11),
    _CgtcapIntCompRjctBadStructCompGP_Type()
)
cgtcapIntCompRjctBadStructCompGP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctBadStructCompGP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctBadStructCompGP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctBadStructCompGP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctBadStructCompGP.setDescription("Number of protocol errors in component portion - rejects with a problem code of badly structured component - general problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctUnrecogLinkedIdIP_Type = Unsigned32
_CgtcapIntCompRjctUnrecogLinkedIdIP_Object = MibScalar
cgtcapIntCompRjctUnrecogLinkedIdIP = _CgtcapIntCompRjctUnrecogLinkedIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 12),
    _CgtcapIntCompRjctUnrecogLinkedIdIP_Type()
)
cgtcapIntCompRjctUnrecogLinkedIdIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogLinkedIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogLinkedIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogLinkedIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogLinkedIdIP.setDescription("Number of protocol errors in component portion - rejects with a problem code of unrecognized linked id - invoke problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctUnrecogInvIdRRP_Type = Unsigned32
_CgtcapIntCompRjctUnrecogInvIdRRP_Object = MibScalar
cgtcapIntCompRjctUnrecogInvIdRRP = _CgtcapIntCompRjctUnrecogInvIdRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 13),
    _CgtcapIntCompRjctUnrecogInvIdRRP_Type()
)
cgtcapIntCompRjctUnrecogInvIdRRP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdRRP.setDescription("Number of protocol errors in component portion - rejects with a problem code of unrecognized invoke id - return result problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctRetRsltUnexpRRP_Type = Unsigned32
_CgtcapIntCompRjctRetRsltUnexpRRP_Object = MibScalar
cgtcapIntCompRjctRetRsltUnexpRRP = _CgtcapIntCompRjctRetRsltUnexpRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 14),
    _CgtcapIntCompRjctRetRsltUnexpRRP_Type()
)
cgtcapIntCompRjctRetRsltUnexpRRP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctRetRsltUnexpRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctRetRsltUnexpRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctRetRsltUnexpRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14 and Table A.2. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctRetRsltUnexpRRP.setDescription("Number of protocol errors in component portion - rejects with a problem code of return result unexpected - return result problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctUnrecogInvIdREP_Type = Unsigned32
_CgtcapIntCompRjctUnrecogInvIdREP_Object = MibScalar
cgtcapIntCompRjctUnrecogInvIdREP = _CgtcapIntCompRjctUnrecogInvIdREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 15),
    _CgtcapIntCompRjctUnrecogInvIdREP_Type()
)
cgtcapIntCompRjctUnrecogInvIdREP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnrecogInvIdREP.setDescription("Number of protocol errors in component portion - rejects with a problem code of unrecognized invoke id - return error problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntCompRjctUnexpRetErrREP_Type = Unsigned32
_CgtcapIntCompRjctUnexpRetErrREP_Object = MibScalar
cgtcapIntCompRjctUnexpRetErrREP = _CgtcapIntCompRjctUnexpRetErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 16),
    _CgtcapIntCompRjctUnexpRetErrREP_Type()
)
cgtcapIntCompRjctUnexpRetErrREP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnexpRetErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnexpRetErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnexpRetErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.2 and Table A.5. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntCompRjctUnexpRetErrREP.setDescription("Number of protocol errors in component portion - rejects with a problem code of return error unexpected - return error problem (Q752/14.2 & 14.5) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctDupInvIdIP_Type = Unsigned32
_CgtcapIntUsrRjctDupInvIdIP_Object = MibScalar
cgtcapIntUsrRjctDupInvIdIP = _CgtcapIntUsrRjctDupInvIdIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 17),
    _CgtcapIntUsrRjctDupInvIdIP_Type()
)
cgtcapIntUsrRjctDupInvIdIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctDupInvIdIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctDupInvIdIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctDupInvIdIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctDupInvIdIP.setDescription("Number of TC user generated rejects - duplicate invoke id - invoke problem (Q752/14.3 & 14.6) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctUnrecogOpIP_Type = Unsigned32
_CgtcapIntUsrRjctUnrecogOpIP_Object = MibScalar
cgtcapIntUsrRjctUnrecogOpIP = _CgtcapIntUsrRjctUnrecogOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 18),
    _CgtcapIntUsrRjctUnrecogOpIP_Type()
)
cgtcapIntUsrRjctUnrecogOpIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogOpIP.setDescription("Number of TC user generated rejects - unrecognized operation - invoke problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctMistypedParamIP_Type = Unsigned32
_CgtcapIntUsrRjctMistypedParamIP_Object = MibScalar
cgtcapIntUsrRjctMistypedParamIP = _CgtcapIntUsrRjctMistypedParamIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 19),
    _CgtcapIntUsrRjctMistypedParamIP_Type()
)
cgtcapIntUsrRjctMistypedParamIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamIP.setDescription("Number of TC user generated rejects - mistyped parameter - invoke problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctResourceLimitIP_Type = Unsigned32
_CgtcapIntUsrRjctResourceLimitIP_Object = MibScalar
cgtcapIntUsrRjctResourceLimitIP = _CgtcapIntUsrRjctResourceLimitIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 20),
    _CgtcapIntUsrRjctResourceLimitIP_Type()
)
cgtcapIntUsrRjctResourceLimitIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctResourceLimitIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctResourceLimitIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctResourceLimitIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctResourceLimitIP.setDescription("Number of TC user generated rejects - resource limitation - invoke problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctInitReleaseIP_Type = Unsigned32
_CgtcapIntUsrRjctInitReleaseIP_Object = MibScalar
cgtcapIntUsrRjctInitReleaseIP = _CgtcapIntUsrRjctInitReleaseIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 21),
    _CgtcapIntUsrRjctInitReleaseIP_Type()
)
cgtcapIntUsrRjctInitReleaseIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctInitReleaseIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctInitReleaseIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctInitReleaseIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctInitReleaseIP.setDescription("Number of TC user generated rejects - initiating release - invoke problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctLinkedRespUnexpIP_Type = Unsigned32
_CgtcapIntUsrRjctLinkedRespUnexpIP_Object = MibScalar
cgtcapIntUsrRjctLinkedRespUnexpIP = _CgtcapIntUsrRjctLinkedRespUnexpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 22),
    _CgtcapIntUsrRjctLinkedRespUnexpIP_Type()
)
cgtcapIntUsrRjctLinkedRespUnexpIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctLinkedRespUnexpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctLinkedRespUnexpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctLinkedRespUnexpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctLinkedRespUnexpIP.setDescription("Number of TC user generated rejects - linked response unexecpted - invoke problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctUnexpLinkedOpIP_Type = Unsigned32
_CgtcapIntUsrRjctUnexpLinkedOpIP_Object = MibScalar
cgtcapIntUsrRjctUnexpLinkedOpIP = _CgtcapIntUsrRjctUnexpLinkedOpIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 23),
    _CgtcapIntUsrRjctUnexpLinkedOpIP_Type()
)
cgtcapIntUsrRjctUnexpLinkedOpIP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpLinkedOpIP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpLinkedOpIP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpLinkedOpIP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpLinkedOpIP.setDescription("Number of TC user generated rejects - unexpected linked operation - invoke problem (Q752/14.3) during this specific gtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctUnrecogErrREP_Type = Unsigned32
_CgtcapIntUsrRjctUnrecogErrREP_Object = MibScalar
cgtcapIntUsrRjctUnrecogErrREP = _CgtcapIntUsrRjctUnrecogErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 24),
    _CgtcapIntUsrRjctUnrecogErrREP_Type()
)
cgtcapIntUsrRjctUnrecogErrREP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnrecogErrREP.setDescription("Number of TC user generated rejects - unrecognized error - return error problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctUnexpErrREP_Type = Unsigned32
_CgtcapIntUsrRjctUnexpErrREP_Object = MibScalar
cgtcapIntUsrRjctUnexpErrREP = _CgtcapIntUsrRjctUnexpErrREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 25),
    _CgtcapIntUsrRjctUnexpErrREP_Type()
)
cgtcapIntUsrRjctUnexpErrREP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpErrREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpErrREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpErrREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctUnexpErrREP.setDescription("Number of TC user generated rejects - unexpected error - return error problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctMistypedParamRRP_Type = Unsigned32
_CgtcapIntUsrRjctMistypedParamRRP_Object = MibScalar
cgtcapIntUsrRjctMistypedParamRRP = _CgtcapIntUsrRjctMistypedParamRRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 26),
    _CgtcapIntUsrRjctMistypedParamRRP_Type()
)
cgtcapIntUsrRjctMistypedParamRRP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamRRP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamRRP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamRRP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamRRP.setDescription("Number of TC user generated rejects - mistyped parameter - return result problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CgtcapIntUsrRjctMistypedParamREP_Type = Unsigned32
_CgtcapIntUsrRjctMistypedParamREP_Object = MibScalar
cgtcapIntUsrRjctMistypedParamREP = _CgtcapIntUsrRjctMistypedParamREP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 1, 9, 27),
    _CgtcapIntUsrRjctMistypedParamREP_Type()
)
cgtcapIntUsrRjctMistypedParamREP.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamREP.setStatus("current")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamREP.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamREP.setReference("ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network Table 14, Table A.3 and Table A.6. TC fault measurements.")
if mibBuilder.loadTexts:
    cgtcapIntUsrRjctMistypedParamREP.setDescription("Number of TC user generated rejects - mistyped parameter - return error problem (Q752/14.3) during this specific cgtcapNotifIntervalDuration interval.")
_CiscoGtcapMIBConform_ObjectIdentity = ObjectIdentity
ciscoGtcapMIBConform = _CiscoGtcapMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2)
)
_CiscoGtcapMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGtcapMIBCompliances = _CiscoGtcapMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 1)
)
_CiscoGtcapMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGtcapMIBGroups = _CiscoGtcapMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2)
)

# Managed Objects groups

ciscoGtcapGlobalEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 1)
)
ciscoGtcapGlobalEntryGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapTranErrorNotifEnabled"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapCompErrorNotifEnabled"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrErrorNotifEnabled"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapThreshldExcdNotifEnabled"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifWindowTime"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUtilSampleInterval"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapStatsInterval"))
)
if mibBuilder.loadTexts:
    ciscoGtcapGlobalEntryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapGlobalEntryGroup.setDescription("Gateway TCAP Scalar objects.")

ciscoGtcapInstTableEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 2)
)
ciscoGtcapInstTableEntryGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalTCMsgsSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalTCMsgsRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalCompSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalCompRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstActiveExceedThresholds"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstUnidirectionalTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstUnidirectionalTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstBeginQueryTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstBeginQueryTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstBeginQueryWOPermTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstBeginQueryWOPermTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstEndResponseTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstEndResponseTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstContinueConvTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstContinueConvTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstContConvWOPermTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstContConvWOPermTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstAbortTranRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstAbortTranSent"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstClass1TCLocalCancelInd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalDiscardsAllReasons"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstProviderAbortsRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalRejectsRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapInstTotalTransactionErr"))
)
if mibBuilder.loadTexts:
    ciscoGtcapInstTableEntryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapInstTableEntryGroup.setDescription("TCAP Instance specific measurement objects.")

ciscogtcapUtilTableEntryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 3)
)
ciscogtcapUtilTableEntryGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapNewTransInInterval"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapMeanOpenTransIdInInterval"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapCumulativeMeanDurationOfTran"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapMaxOpenTransIdInInterval"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUtilEndTimestamp"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUtilPhysicalIndex"))
)
if mibBuilder.loadTexts:
    ciscogtcapUtilTableEntryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscogtcapUtilTableEntryGroup.setDescription("TCAP Instance specific utilization measurement objects.")

ciscoGtcapProtoTranRcvdErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 4)
)
ciscoGtcapProtoTranRcvdErrorsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtRcvdUnrecogMsgType"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtRcvdIncorrectTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtRcvdBadFmtTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtRcvdUnrecogTID"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtRcvdResrcLimit"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoTranRcvdErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapProtoTranRcvdErrorsGroup.setDescription("Protocol errors received in Transaction sublayer.")

ciscoGtcapProtoTranSentErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 5)
)
ciscoGtcapProtoTranSentErrorsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtSentUnrecogMsgType"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtSentIncorrectTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtSentBadFmtTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtSentUnrecogTID"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrTranAbrtSentResrcLimit"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoTranSentErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapProtoTranSentErrorsGroup.setDescription("Protocol errors sent in Transaction sublayer.")

ciscoGtcapProtoCompErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 6)
)
ciscoGtcapProtoCompErrorsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdUnrecogCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentUnrecogCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdMistypedCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentMistypedCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdBadStructCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentBadStructCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdUnrecogLinkedIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentUnrecogLinkedIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdUnrecogInvIdRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentUnrecogInvIdRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdRetRsltUnexpRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentRetRsltUnexpRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdUnrecogInvIdREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentUnrecogInvIdREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctRcvdUnexpRetErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapPrCompRjctSentUnexpRetErrREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoCompErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapProtoCompErrorsGroup.setDescription("Protocol errors in Component sublayer.")

ciscoGtcapUsrRjctRcvdErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 7)
)
ciscoGtcapUsrRjctRcvdErrorsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdDupInvIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdUnrecogOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdMistypedParamIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdResourceLimitIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdInitReleaseIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdLinkedRespUnexpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdUnexpLinkedOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdUnrecogErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdUnexpErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdMistypedParamRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctRcvdMistypedParamREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapUsrRjctRcvdErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapUsrRjctRcvdErrorsGroup.setDescription("TCAP user generated errors received.")

ciscoGtcapProtoCompSentErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 8)
)
ciscoGtcapProtoCompSentErrorsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentDupInvIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentUnrecogOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentMistypedParamIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentResourceLimitIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentInitReleaseIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentLinkedRespUnexpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentUnexpLinkedOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentUnrecogErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentUnexpErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentMistypedParamRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapUsrRjctSentMistypedParamREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoCompSentErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapProtoCompSentErrorsGroup.setDescription("Protocol errors sent in Component sublayer.")

ciscoGtcapNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 9)
)
ciscoGtcapNotifInfoGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntervalActiveTranExceeds"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapTCUser"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogMsgType"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtIncorrectTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtBadFmtTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogTID"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtResrcLimit"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctMistypedCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctBadStructCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogLinkedIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctRetRsltUnexpRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnexpRetErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctDupInvIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctResourceLimitIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctInitReleaseIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctLinkedRespUnexpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpLinkedOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGtcapNotifInfoGroup.setDescription("TCAP notification information objects.")


# Notification objects

ciscoGtcapProtoErrTranAbortRcvd = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 1)
)
ciscoGtcapProtoErrTranAbortRcvd.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogMsgType"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtIncorrectTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtBadFmtTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogTID"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtResrcLimit"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrTranAbortRcvd.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrTranAbortRcvd.setDescription("The notification is generated, when a nonzero number of any of the protocol errors in transaction portion is received during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total protocol errors during the entire cgtcapNotifIntervalDuration interval Q752/14.1")

ciscoGtcapProtoErrTranAbortSent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 2)
)
ciscoGtcapProtoErrTranAbortSent.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapTCUser"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogMsgType"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtIncorrectTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtBadFmtTP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtUnrecogTID"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntTranAbrtResrcLimit"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrTranAbortSent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrTranAbortSent.setDescription("The notification is generated, when a nonzero number of any of the protocol errors in transaction portion is sent during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total protocol errors during the entire cgtcapNotifIntervalDuration interval Q752/14.4")

ciscoGtcapProtoErrCompRejectRcvd = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 3)
)
ciscoGtcapProtoErrCompRejectRcvd.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctMistypedCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctBadStructCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogLinkedIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctRetRsltUnexpRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnexpRetErrREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrCompRejectRcvd.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrCompRejectRcvd.setDescription("The notification is generated, when a nonzero number of any of the protocol errors in component portion is received during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total protocol errors during the entire cgtcapNotifIntervalDuration interval Q752/14.2")

ciscoGtcapProtoErrCompRejectSent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 4)
)
ciscoGtcapProtoErrCompRejectSent.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctMistypedCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctBadStructCompGP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogLinkedIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctRetRsltUnexpRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnrecogInvIdREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntCompRjctUnexpRetErrREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrCompRejectSent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapProtoErrCompRejectSent.setDescription("The notification is generated, when a nonzero number of any of the protocol errors in component portion is sent during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total protocol errors during the entire cgtcapNotifIntervalDuration interval Q752/14.5")

ciscoGtcapTCUserErrRejectRcvd = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 5)
)
ciscoGtcapTCUserErrRejectRcvd.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctDupInvIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctResourceLimitIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctInitReleaseIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctLinkedRespUnexpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpLinkedOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapTCUserErrRejectRcvd.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapTCUserErrRejectRcvd.setDescription("The notification is generated, when a nonzero number of any of the TC user errors is received during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total TC User errors during the entire cgtcapNotifIntervalDuration interval Q752/14.3")

ciscoGtcapTCUserErrRejectSent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 6)
)
ciscoGtcapTCUserErrRejectSent.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapTCUser"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctDupInvIdIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctResourceLimitIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctInitReleaseIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctLinkedRespUnexpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpLinkedOpIP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnrecogErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctUnexpErrREP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamRRP"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntUsrRjctMistypedParamREP"))
)
if mibBuilder.loadTexts:
    ciscoGtcapTCUserErrRejectSent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapTCUserErrRejectSent.setDescription("The notification is generated, when a nonzero number of any of the TC user errors is sent during the cgtcapNotifIntervalDuration, for the first time in the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the counters indicating the total TC User errors during the entire cgtcapNotifIntervalDuration interval Q752/14.6")

ciscoGtcapActiveTranExceedThreshold = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 0, 7)
)
ciscoGtcapActiveTranExceedThreshold.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapNotifIntervalDuration"),
        ("CISCO-ITP-GTCAP-MIB", "cgtcapIntervalActiveTranExceeds"))
)
if mibBuilder.loadTexts:
    ciscoGtcapActiveTranExceedThreshold.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapActiveTranExceedThreshold.setDescription("The notification generated when the number of open transaction IDs is greater than the thresholds during the configured cgtcapNotifIntervalDuration. During such cases, this notification will be sent at the end of the cgtcapNotifIntervalDuration interval, with the cgtcapIntervalActiveTranExceeds indicating the total exceeded open transactions during the entire cgtcapNotifIntervalDuration interval Q752/13.11")


# Notifications groups

ciscoGtcapNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 2, 10)
)
ciscoGtcapNotificationsGroup.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoErrTranAbortRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoErrTranAbortSent"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoErrCompRejectRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoErrCompRejectSent"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapTCUserErrRejectRcvd"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapTCUserErrRejectSent"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapActiveTranExceedThreshold"))
)
if mibBuilder.loadTexts:
    ciscoGtcapNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapNotificationsGroup.setDescription("TCAP notification objects.")


# Agent capabilities


# Module compliance

ciscoGtcapMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 695, 2, 1, 1)
)
ciscoGtcapMIBCompliance.setObjects(
      *(("CISCO-ITP-GTCAP-MIB", "ciscoGtcapGlobalEntryGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapInstTableEntryGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscogtcapUtilTableEntryGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoTranRcvdErrorsGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoTranSentErrorsGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoCompErrorsGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapUsrRjctRcvdErrorsGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapProtoCompSentErrorsGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapNotifInfoGroup"),
        ("CISCO-ITP-GTCAP-MIB", "ciscoGtcapNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGtcapMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGtcapMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ITP-GTCAP-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GTCAP-MIB",
    **{"CItpTcTCAPUser": CItpTcTCAPUser,
       "ciscoGtcapMIB": ciscoGtcapMIB,
       "ciscoGtcapMIBNotifs": ciscoGtcapMIBNotifs,
       "ciscoGtcapProtoErrTranAbortRcvd": ciscoGtcapProtoErrTranAbortRcvd,
       "ciscoGtcapProtoErrTranAbortSent": ciscoGtcapProtoErrTranAbortSent,
       "ciscoGtcapProtoErrCompRejectRcvd": ciscoGtcapProtoErrCompRejectRcvd,
       "ciscoGtcapProtoErrCompRejectSent": ciscoGtcapProtoErrCompRejectSent,
       "ciscoGtcapTCUserErrRejectRcvd": ciscoGtcapTCUserErrRejectRcvd,
       "ciscoGtcapTCUserErrRejectSent": ciscoGtcapTCUserErrRejectSent,
       "ciscoGtcapActiveTranExceedThreshold": ciscoGtcapActiveTranExceedThreshold,
       "ciscoGtcapMIBObjects": ciscoGtcapMIBObjects,
       "cgtcapScalars": cgtcapScalars,
       "cgtcapTranErrorNotifEnabled": cgtcapTranErrorNotifEnabled,
       "cgtcapCompErrorNotifEnabled": cgtcapCompErrorNotifEnabled,
       "cgtcapUsrErrorNotifEnabled": cgtcapUsrErrorNotifEnabled,
       "cgtcapThreshldExcdNotifEnabled": cgtcapThreshldExcdNotifEnabled,
       "cgtcapNotifWindowTime": cgtcapNotifWindowTime,
       "cgtcapUtilSampleInterval": cgtcapUtilSampleInterval,
       "cgtcapStatsInterval": cgtcapStatsInterval,
       "cgtcapInst": cgtcapInst,
       "cgtcapInstTable": cgtcapInstTable,
       "cgtcapInstTableEntry": cgtcapInstTableEntry,
       "cgtcapInstTotalTCMsgsSent": cgtcapInstTotalTCMsgsSent,
       "cgtcapInstTotalTCMsgsRcvd": cgtcapInstTotalTCMsgsRcvd,
       "cgtcapInstTotalCompSent": cgtcapInstTotalCompSent,
       "cgtcapInstTotalCompRcvd": cgtcapInstTotalCompRcvd,
       "cgtcapInstActiveExceedThresholds": cgtcapInstActiveExceedThresholds,
       "cgtcapInstUnidirectionalTranRcvd": cgtcapInstUnidirectionalTranRcvd,
       "cgtcapInstUnidirectionalTranSent": cgtcapInstUnidirectionalTranSent,
       "cgtcapInstBeginQueryTranRcvd": cgtcapInstBeginQueryTranRcvd,
       "cgtcapInstBeginQueryTranSent": cgtcapInstBeginQueryTranSent,
       "cgtcapInstBeginQueryWOPermTranRcvd": cgtcapInstBeginQueryWOPermTranRcvd,
       "cgtcapInstBeginQueryWOPermTranSent": cgtcapInstBeginQueryWOPermTranSent,
       "cgtcapInstEndResponseTranRcvd": cgtcapInstEndResponseTranRcvd,
       "cgtcapInstEndResponseTranSent": cgtcapInstEndResponseTranSent,
       "cgtcapInstContinueConvTranRcvd": cgtcapInstContinueConvTranRcvd,
       "cgtcapInstContinueConvTranSent": cgtcapInstContinueConvTranSent,
       "cgtcapInstContConvWOPermTranRcvd": cgtcapInstContConvWOPermTranRcvd,
       "cgtcapInstContConvWOPermTranSent": cgtcapInstContConvWOPermTranSent,
       "cgtcapInstAbortTranRcvd": cgtcapInstAbortTranRcvd,
       "cgtcapInstAbortTranSent": cgtcapInstAbortTranSent,
       "cgtcapInstClass1TCLocalCancelInd": cgtcapInstClass1TCLocalCancelInd,
       "cgtcapInstTotalDiscardsAllReasons": cgtcapInstTotalDiscardsAllReasons,
       "cgtcapInstProviderAbortsRcvd": cgtcapInstProviderAbortsRcvd,
       "cgtcapInstTotalRejectsRcvd": cgtcapInstTotalRejectsRcvd,
       "cgtcapInstTotalTransactionErr": cgtcapInstTotalTransactionErr,
       "cgtcapUtil": cgtcapUtil,
       "cgtcapUtilTable": cgtcapUtilTable,
       "cgtcapUtilTableEntry": cgtcapUtilTableEntry,
       "cgtcapUtilSlot": cgtcapUtilSlot,
       "cgtcapUser": cgtcapUser,
       "cgtcapNewTransInInterval": cgtcapNewTransInInterval,
       "cgtcapMeanOpenTransIdInInterval": cgtcapMeanOpenTransIdInInterval,
       "cgtcapCumulativeMeanDurationOfTran": cgtcapCumulativeMeanDurationOfTran,
       "cgtcapMaxOpenTransIdInInterval": cgtcapMaxOpenTransIdInInterval,
       "cgtcapUtilEndTimestamp": cgtcapUtilEndTimestamp,
       "cgtcapUtilPhysicalIndex": cgtcapUtilPhysicalIndex,
       "cgtcapPrErrTranRcvd": cgtcapPrErrTranRcvd,
       "cgtcapProtoTranRcvdErrorsTable": cgtcapProtoTranRcvdErrorsTable,
       "cgtcapProtoTranRcvdErrorsTableEntry": cgtcapProtoTranRcvdErrorsTableEntry,
       "cgtcapPrTranAbrtRcvdUnrecogMsgType": cgtcapPrTranAbrtRcvdUnrecogMsgType,
       "cgtcapPrTranAbrtRcvdIncorrectTP": cgtcapPrTranAbrtRcvdIncorrectTP,
       "cgtcapPrTranAbrtRcvdBadFmtTP": cgtcapPrTranAbrtRcvdBadFmtTP,
       "cgtcapPrTranAbrtRcvdUnrecogTID": cgtcapPrTranAbrtRcvdUnrecogTID,
       "cgtcapPrTranAbrtRcvdResrcLimit": cgtcapPrTranAbrtRcvdResrcLimit,
       "cgtcapPrErrTranSent": cgtcapPrErrTranSent,
       "cgtcapProtoTranSentErrorsTable": cgtcapProtoTranSentErrorsTable,
       "cgtcapProtoTranSentErrorsTableEntry": cgtcapProtoTranSentErrorsTableEntry,
       "cgtcapPrTranAbrtSentUnrecogMsgType": cgtcapPrTranAbrtSentUnrecogMsgType,
       "cgtcapPrTranAbrtSentIncorrectTP": cgtcapPrTranAbrtSentIncorrectTP,
       "cgtcapPrTranAbrtSentBadFmtTP": cgtcapPrTranAbrtSentBadFmtTP,
       "cgtcapPrTranAbrtSentUnrecogTID": cgtcapPrTranAbrtSentUnrecogTID,
       "cgtcapPrTranAbrtSentResrcLimit": cgtcapPrTranAbrtSentResrcLimit,
       "cgtcapPrErrComp": cgtcapPrErrComp,
       "cgtcapProtoCompErrorsTable": cgtcapProtoCompErrorsTable,
       "cgtcapProtoCompErrorsTableEntry": cgtcapProtoCompErrorsTableEntry,
       "cgtcapPrCompRjctRcvdUnrecogCompGP": cgtcapPrCompRjctRcvdUnrecogCompGP,
       "cgtcapPrCompRjctSentUnrecogCompGP": cgtcapPrCompRjctSentUnrecogCompGP,
       "cgtcapPrCompRjctRcvdMistypedCompGP": cgtcapPrCompRjctRcvdMistypedCompGP,
       "cgtcapPrCompRjctSentMistypedCompGP": cgtcapPrCompRjctSentMistypedCompGP,
       "cgtcapPrCompRjctRcvdBadStructCompGP": cgtcapPrCompRjctRcvdBadStructCompGP,
       "cgtcapPrCompRjctSentBadStructCompGP": cgtcapPrCompRjctSentBadStructCompGP,
       "cgtcapPrCompRjctRcvdUnrecogLinkedIdIP": cgtcapPrCompRjctRcvdUnrecogLinkedIdIP,
       "cgtcapPrCompRjctSentUnrecogLinkedIdIP": cgtcapPrCompRjctSentUnrecogLinkedIdIP,
       "cgtcapPrCompRjctRcvdUnrecogInvIdRRP": cgtcapPrCompRjctRcvdUnrecogInvIdRRP,
       "cgtcapPrCompRjctSentUnrecogInvIdRRP": cgtcapPrCompRjctSentUnrecogInvIdRRP,
       "cgtcapPrCompRjctRcvdRetRsltUnexpRRP": cgtcapPrCompRjctRcvdRetRsltUnexpRRP,
       "cgtcapPrCompRjctSentRetRsltUnexpRRP": cgtcapPrCompRjctSentRetRsltUnexpRRP,
       "cgtcapPrCompRjctRcvdUnrecogInvIdREP": cgtcapPrCompRjctRcvdUnrecogInvIdREP,
       "cgtcapPrCompRjctSentUnrecogInvIdREP": cgtcapPrCompRjctSentUnrecogInvIdREP,
       "cgtcapPrCompRjctRcvdUnexpRetErrREP": cgtcapPrCompRjctRcvdUnexpRetErrREP,
       "cgtcapPrCompRjctSentUnexpRetErrREP": cgtcapPrCompRjctSentUnexpRetErrREP,
       "cgtcapUsrErrRcvd": cgtcapUsrErrRcvd,
       "cgtcapUsrRjctRcvdErrorsTable": cgtcapUsrRjctRcvdErrorsTable,
       "cgtcapUsrRjctRcvdErrorsTableEntry": cgtcapUsrRjctRcvdErrorsTableEntry,
       "cgtcapUsrRjctRcvdDupInvIdIP": cgtcapUsrRjctRcvdDupInvIdIP,
       "cgtcapUsrRjctRcvdUnrecogOpIP": cgtcapUsrRjctRcvdUnrecogOpIP,
       "cgtcapUsrRjctRcvdMistypedParamIP": cgtcapUsrRjctRcvdMistypedParamIP,
       "cgtcapUsrRjctRcvdResourceLimitIP": cgtcapUsrRjctRcvdResourceLimitIP,
       "cgtcapUsrRjctRcvdInitReleaseIP": cgtcapUsrRjctRcvdInitReleaseIP,
       "cgtcapUsrRjctRcvdLinkedRespUnexpIP": cgtcapUsrRjctRcvdLinkedRespUnexpIP,
       "cgtcapUsrRjctRcvdUnexpLinkedOpIP": cgtcapUsrRjctRcvdUnexpLinkedOpIP,
       "cgtcapUsrRjctRcvdUnrecogErrREP": cgtcapUsrRjctRcvdUnrecogErrREP,
       "cgtcapUsrRjctRcvdUnexpErrREP": cgtcapUsrRjctRcvdUnexpErrREP,
       "cgtcapUsrRjctRcvdMistypedParamRRP": cgtcapUsrRjctRcvdMistypedParamRRP,
       "cgtcapUsrRjctRcvdMistypedParamREP": cgtcapUsrRjctRcvdMistypedParamREP,
       "cgtcapUsrErrSent": cgtcapUsrErrSent,
       "cgtcapUsrRjctSentErrorsTable": cgtcapUsrRjctSentErrorsTable,
       "cgtcapUsrRjctSentErrorsTableEntry": cgtcapUsrRjctSentErrorsTableEntry,
       "cgtcapUsrRjctSentDupInvIdIP": cgtcapUsrRjctSentDupInvIdIP,
       "cgtcapUsrRjctSentUnrecogOpIP": cgtcapUsrRjctSentUnrecogOpIP,
       "cgtcapUsrRjctSentMistypedParamIP": cgtcapUsrRjctSentMistypedParamIP,
       "cgtcapUsrRjctSentResourceLimitIP": cgtcapUsrRjctSentResourceLimitIP,
       "cgtcapUsrRjctSentInitReleaseIP": cgtcapUsrRjctSentInitReleaseIP,
       "cgtcapUsrRjctSentLinkedRespUnexpIP": cgtcapUsrRjctSentLinkedRespUnexpIP,
       "cgtcapUsrRjctSentUnexpLinkedOpIP": cgtcapUsrRjctSentUnexpLinkedOpIP,
       "cgtcapUsrRjctSentUnrecogErrREP": cgtcapUsrRjctSentUnrecogErrREP,
       "cgtcapUsrRjctSentUnexpErrREP": cgtcapUsrRjctSentUnexpErrREP,
       "cgtcapUsrRjctSentMistypedParamRRP": cgtcapUsrRjctSentMistypedParamRRP,
       "cgtcapUsrRjctSentMistypedParamREP": cgtcapUsrRjctSentMistypedParamREP,
       "cgtcapNotifInfo": cgtcapNotifInfo,
       "cgtcapNotifIntervalDuration": cgtcapNotifIntervalDuration,
       "cgtcapIntervalActiveTranExceeds": cgtcapIntervalActiveTranExceeds,
       "cgtcapTCUser": cgtcapTCUser,
       "cgtcapIntTranAbrtUnrecogMsgType": cgtcapIntTranAbrtUnrecogMsgType,
       "cgtcapIntTranAbrtIncorrectTP": cgtcapIntTranAbrtIncorrectTP,
       "cgtcapIntTranAbrtBadFmtTP": cgtcapIntTranAbrtBadFmtTP,
       "cgtcapIntTranAbrtUnrecogTID": cgtcapIntTranAbrtUnrecogTID,
       "cgtcapIntTranAbrtResrcLimit": cgtcapIntTranAbrtResrcLimit,
       "cgtcapIntCompRjctUnrecogCompGP": cgtcapIntCompRjctUnrecogCompGP,
       "cgtcapIntCompRjctMistypedCompGP": cgtcapIntCompRjctMistypedCompGP,
       "cgtcapIntCompRjctBadStructCompGP": cgtcapIntCompRjctBadStructCompGP,
       "cgtcapIntCompRjctUnrecogLinkedIdIP": cgtcapIntCompRjctUnrecogLinkedIdIP,
       "cgtcapIntCompRjctUnrecogInvIdRRP": cgtcapIntCompRjctUnrecogInvIdRRP,
       "cgtcapIntCompRjctRetRsltUnexpRRP": cgtcapIntCompRjctRetRsltUnexpRRP,
       "cgtcapIntCompRjctUnrecogInvIdREP": cgtcapIntCompRjctUnrecogInvIdREP,
       "cgtcapIntCompRjctUnexpRetErrREP": cgtcapIntCompRjctUnexpRetErrREP,
       "cgtcapIntUsrRjctDupInvIdIP": cgtcapIntUsrRjctDupInvIdIP,
       "cgtcapIntUsrRjctUnrecogOpIP": cgtcapIntUsrRjctUnrecogOpIP,
       "cgtcapIntUsrRjctMistypedParamIP": cgtcapIntUsrRjctMistypedParamIP,
       "cgtcapIntUsrRjctResourceLimitIP": cgtcapIntUsrRjctResourceLimitIP,
       "cgtcapIntUsrRjctInitReleaseIP": cgtcapIntUsrRjctInitReleaseIP,
       "cgtcapIntUsrRjctLinkedRespUnexpIP": cgtcapIntUsrRjctLinkedRespUnexpIP,
       "cgtcapIntUsrRjctUnexpLinkedOpIP": cgtcapIntUsrRjctUnexpLinkedOpIP,
       "cgtcapIntUsrRjctUnrecogErrREP": cgtcapIntUsrRjctUnrecogErrREP,
       "cgtcapIntUsrRjctUnexpErrREP": cgtcapIntUsrRjctUnexpErrREP,
       "cgtcapIntUsrRjctMistypedParamRRP": cgtcapIntUsrRjctMistypedParamRRP,
       "cgtcapIntUsrRjctMistypedParamREP": cgtcapIntUsrRjctMistypedParamREP,
       "ciscoGtcapMIBConform": ciscoGtcapMIBConform,
       "ciscoGtcapMIBCompliances": ciscoGtcapMIBCompliances,
       "ciscoGtcapMIBCompliance": ciscoGtcapMIBCompliance,
       "ciscoGtcapMIBGroups": ciscoGtcapMIBGroups,
       "ciscoGtcapGlobalEntryGroup": ciscoGtcapGlobalEntryGroup,
       "ciscoGtcapInstTableEntryGroup": ciscoGtcapInstTableEntryGroup,
       "ciscogtcapUtilTableEntryGroup": ciscogtcapUtilTableEntryGroup,
       "ciscoGtcapProtoTranRcvdErrorsGroup": ciscoGtcapProtoTranRcvdErrorsGroup,
       "ciscoGtcapProtoTranSentErrorsGroup": ciscoGtcapProtoTranSentErrorsGroup,
       "ciscoGtcapProtoCompErrorsGroup": ciscoGtcapProtoCompErrorsGroup,
       "ciscoGtcapUsrRjctRcvdErrorsGroup": ciscoGtcapUsrRjctRcvdErrorsGroup,
       "ciscoGtcapProtoCompSentErrorsGroup": ciscoGtcapProtoCompSentErrorsGroup,
       "ciscoGtcapNotifInfoGroup": ciscoGtcapNotifInfoGroup,
       "ciscoGtcapNotificationsGroup": ciscoGtcapNotificationsGroup}
)
