# SNMP MIB module (CISCO-GGSN-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GGSN-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:32 2026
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

(TimeIntervalMin,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "TimeIntervalMin")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoGgsnExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647)
)
if mibBuilder.loadTexts:
    ciscoGgsnExtMIB.setRevisions(
        ("2011-03-18 00:00",
         "2010-06-11 00:00",
         "2009-09-17 00:00",
         "2009-01-30 00:00",
         "2008-01-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGgsnExtMIB.setLastUpdated("201103180000Z")
if mibBuilder.loadTexts:
    ciscoGgsnExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGgsnExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGgsnExtMIB.setDescription("This MIB module extends the CISCO-GGSN-MIB. This MIB module manages the Gateway GPRS Support Node (GGSN) devices. A GGSN device provides interworking with external packet-data network of a particular GPRS service provider. It provides a combination of IP routing and GPRS specific functionality to support mobile users. A PDP context on the GGSN device contains the mobile users session information, during an active session. This information is used by the device to control the session. An active PDP context is created when a mobile station's service request is authenticated and served by the GGSN device. Acronyms and terms: APN Access Point Name CDR Call Detail Record COA Change of Authorization CSG2 Content Services Gateway (2nd Generation) DT Direct Tunnel DFP Dynamic Feedback Protocol GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GTP GPRS Tunneling Protocol IE Information Element IMEI International Mobile Equipment Identification IMSI International Mobile Subscriber Identification MCC Mobile Country Code MNC Mobile Network Code MS Mobile Station MSISDN Mobile Station ISDN number PDP Packet Data Protocol PDN Packet Data Network PPP Point-to-Point Protocol RNC Radio Network Controller SGSN Serving GPRS Support Node REFERENCE [1] GSM 03.60: Digital cellular telecommunications system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 2. V7.1.0 [2] GSM 09.60: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface. V7.3.0 [3] 3GPP; Technical Specification Group Services and System Aspects; QoS Concept and Architecture. 3G TS 23.107 v3.2.0. [4] 3GPP; Technical Specification Group Core Network; General Packet Radio Service(GPRS); GPRS Tunnelling Protocol (GTP) across Gn and Gp Interface (Release 7). 3G TS 29.060 v7.5.1. [5] 3GPP: Technical Specification Group Core Network; Policy control over Go interface (Release 5). 3GPP TS 29.207 V5.2.0 [6] 3GPP: Technical Specification Group Services and System Aspects; General Packet Radio Service (GPRS); Service Description (Release 7) 3GPP TS 23.060 V7.4.0 [7] 3GPP: Technical Specification Group Services and System Aspects; One Tunnel Functional description; (Release 7) 3GPP TR 23.809 V1.0.0")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGgsnExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGgsnExtMIBNotifs = _CiscoGgsnExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 0)
)
_CiscoGgsnExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGgsnExtMIBObjects = _CiscoGgsnExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1)
)
_CiscoGgsnExtStatistics_ObjectIdentity = ObjectIdentity
ciscoGgsnExtStatistics = _CiscoGgsnExtStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1)
)
_CGgsnExtNoWaitSgsnLocalDelPDPs_Type = Counter32
_CGgsnExtNoWaitSgsnLocalDelPDPs_Object = MibScalar
cGgsnExtNoWaitSgsnLocalDelPDPs = _CGgsnExtNoWaitSgsnLocalDelPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 1),
    _CGgsnExtNoWaitSgsnLocalDelPDPs_Type()
)
cGgsnExtNoWaitSgsnLocalDelPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtNoWaitSgsnLocalDelPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtNoWaitSgsnLocalDelPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtNoWaitSgsnLocalDelPDPs.setDescription("This object indicates the total number of PDPs deleted in GGSN without waiting for a delete context response from the SGSN.")
_CGgsnExtNoReqSgsnLocalDelPDPs_Type = Counter32
_CGgsnExtNoReqSgsnLocalDelPDPs_Object = MibScalar
cGgsnExtNoReqSgsnLocalDelPDPs = _CGgsnExtNoReqSgsnLocalDelPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 2),
    _CGgsnExtNoReqSgsnLocalDelPDPs_Type()
)
cGgsnExtNoReqSgsnLocalDelPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtNoReqSgsnLocalDelPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtNoReqSgsnLocalDelPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtNoReqSgsnLocalDelPDPs.setDescription("This object indicates the total number of PDPs deleted in GGSN without sending a delete request to the SGSN.")
_CGgsnExtSentPdpUpdateReqs_Type = Counter32
_CGgsnExtSentPdpUpdateReqs_Object = MibScalar
cGgsnExtSentPdpUpdateReqs = _CGgsnExtSentPdpUpdateReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 3),
    _CGgsnExtSentPdpUpdateReqs_Type()
)
cGgsnExtSentPdpUpdateReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSentPdpUpdateReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSentPdpUpdateReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtSentPdpUpdateReqs.setDescription("This object indicates the total number of GGSN initiated update PDP context requests sent to SGSN.")
_CGgsnExtRcvdSuccPdpUpdateResponses_Type = Counter32
_CGgsnExtRcvdSuccPdpUpdateResponses_Object = MibScalar
cGgsnExtRcvdSuccPdpUpdateResponses = _CGgsnExtRcvdSuccPdpUpdateResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 4),
    _CGgsnExtRcvdSuccPdpUpdateResponses_Type()
)
cGgsnExtRcvdSuccPdpUpdateResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtRcvdSuccPdpUpdateResponses.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtRcvdSuccPdpUpdateResponses.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtRcvdSuccPdpUpdateResponses.setDescription("This object represents the total number of update PDP context responses received from the SGSN for the GGSN initiated update requests.")
_CGgsnExtRcvdCoaMsgs_Type = Counter32
_CGgsnExtRcvdCoaMsgs_Object = MibScalar
cGgsnExtRcvdCoaMsgs = _CGgsnExtRcvdCoaMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 5),
    _CGgsnExtRcvdCoaMsgs_Type()
)
cGgsnExtRcvdCoaMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtRcvdCoaMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtRcvdCoaMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtRcvdCoaMsgs.setReference("RFC 3576 - Dynamic Authorization Extensions to Remote Authentication Dial In User Service (RADIUS)")
if mibBuilder.loadTexts:
    cGgsnExtRcvdCoaMsgs.setDescription("This object indicates the total number of Change of Authorization (COA) messages received at GGSN.")
_CGgsnExtDiscardedCoaMsgs_Type = Counter32
_CGgsnExtDiscardedCoaMsgs_Object = MibScalar
cGgsnExtDiscardedCoaMsgs = _CGgsnExtDiscardedCoaMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 6),
    _CGgsnExtDiscardedCoaMsgs_Type()
)
cGgsnExtDiscardedCoaMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtDiscardedCoaMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDiscardedCoaMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtDiscardedCoaMsgs.setDescription("This object indicates the total number of COA messges dropped at GGSN.")
_CGgsnExtSentCoaUpdateReqs_Type = Counter32
_CGgsnExtSentCoaUpdateReqs_Object = MibScalar
cGgsnExtSentCoaUpdateReqs = _CGgsnExtSentCoaUpdateReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 7),
    _CGgsnExtSentCoaUpdateReqs_Type()
)
cGgsnExtSentCoaUpdateReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSentCoaUpdateReqs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSentCoaUpdateReqs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtSentCoaUpdateReqs.setDescription("This object indicates the total number of COA initiated update PDP requests for QOS change sent from GGSN.")
_CGgsnExtSentErrorIndications_Type = Counter32
_CGgsnExtSentErrorIndications_Object = MibScalar
cGgsnExtSentErrorIndications = _CGgsnExtSentErrorIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 8),
    _CGgsnExtSentErrorIndications_Type()
)
cGgsnExtSentErrorIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSentErrorIndications.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSentErrorIndications.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtSentErrorIndications.setReference("3GPP TS 23.060 V7.4.0 General Packet Radio Service (GPRS); Service description; Stage 2 (Release 7)")
if mibBuilder.loadTexts:
    cGgsnExtSentErrorIndications.setDescription("This object indicates the number of error indication messages sent from GGSN. Trigger condition: A error indication message will be sent from GGSN when a data packet is received for a non-existent PDP context.")
_CGgsnExtRcvdErrorIndications_Type = Counter32
_CGgsnExtRcvdErrorIndications_Object = MibScalar
cGgsnExtRcvdErrorIndications = _CGgsnExtRcvdErrorIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 9),
    _CGgsnExtRcvdErrorIndications_Type()
)
cGgsnExtRcvdErrorIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtRcvdErrorIndications.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtRcvdErrorIndications.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtRcvdErrorIndications.setReference("3GPP TS 23.060 v7.4.0 General Packet Radio Service (GPRS); Service description; Stage 2 (Release 7)")
if mibBuilder.loadTexts:
    cGgsnExtRcvdErrorIndications.setDescription("This object indicates the number of error indication messages received on GGSN.")
_CGgsnExtTotalDtEnabled_Type = Counter32
_CGgsnExtTotalDtEnabled_Object = MibScalar
cGgsnExtTotalDtEnabled = _CGgsnExtTotalDtEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 10),
    _CGgsnExtTotalDtEnabled_Type()
)
cGgsnExtTotalDtEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTotalDtEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTotalDtEnabled.setDescription("This object indicates the number of times Direct tunnel is enabled for the PDP contexts in GGSN.")
_CGgsnExtRcvdDtPdpErrorIndications_Type = Counter32
_CGgsnExtRcvdDtPdpErrorIndications_Object = MibScalar
cGgsnExtRcvdDtPdpErrorIndications = _CGgsnExtRcvdDtPdpErrorIndications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 11),
    _CGgsnExtRcvdDtPdpErrorIndications_Type()
)
cGgsnExtRcvdDtPdpErrorIndications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtRcvdDtPdpErrorIndications.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtRcvdDtPdpErrorIndications.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtRcvdDtPdpErrorIndications.setReference("3GPP TR 23.809 v1.0.0: 3rd Generation Partnership Project; Technical Specification Group Services and System Aspects; One Tunnel Functional description;(Release 7)")
if mibBuilder.loadTexts:
    cGgsnExtRcvdDtPdpErrorIndications.setDescription("This object indicates the total number of error indications received for Direct Tunnel PDP contexts from the RNC.")
_CGgsnExtTotalDtUpdFailDeletedPDPs_Type = Counter32
_CGgsnExtTotalDtUpdFailDeletedPDPs_Object = MibScalar
cGgsnExtTotalDtUpdFailDeletedPDPs = _CGgsnExtTotalDtUpdFailDeletedPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 12),
    _CGgsnExtTotalDtUpdFailDeletedPDPs_Type()
)
cGgsnExtTotalDtUpdFailDeletedPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTotalDtUpdFailDeletedPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTotalDtUpdFailDeletedPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtTotalDtUpdFailDeletedPDPs.setDescription("This object indicates the total number of Direct tunnel PDP contexts deleted due to update response failure. Trigger condition: If the GGSN initiated update request is triggered by the error indication from RNC and the response is received with cause value other than 'request accepted' then the PDP is deleted locally in GGSN.")
_CGgsnExtThruputStatsTable_Object = MibTable
cGgsnExtThruputStatsTable = _CGgsnExtThruputStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13)
)
if mibBuilder.loadTexts:
    cGgsnExtThruputStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputStatsTable.setDescription("This table contains the global GTP throughput statistics on this GGSN for a configurable duration set in cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo. Once the cGgsnThruputIntervalOne is set to some valid value, the data throughput collections gets started. The data throughput collection is updated periodically for each expiry of configured throughput interval to the corresponding objects in the cGgsnThruputStatsTable. cGgsnThruputIntervalTwo is just an option for a second throughput collection for a different throughput interval time.")
_CGgsnExtThruputStatsEntry_Object = MibTableRow
cGgsnExtThruputStatsEntry = _CGgsnExtThruputStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1)
)
cGgsnExtThruputStatsEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtThruputInterval"),
)
if mibBuilder.loadTexts:
    cGgsnExtThruputStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputStatsEntry.setDescription("Creation of row(s) will happen when there is a valid value set to cGgsnThruputIntervalOne or cGgsnThruputIntervalTwo. Deletion of row(s) will happen when the throughput intervals (cGgsnThruputIntervalOne, cGgsnThruputIntervalTwo) are unset.")


class _CGgsnExtThruputInterval_Type(Integer32):
    """Custom type cGgsnExtThruputInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnExtThruputInterval_Type.__name__ = "Integer32"
_CGgsnExtThruputInterval_Object = MibTableColumn
cGgsnExtThruputInterval = _CGgsnExtThruputInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 1),
    _CGgsnExtThruputInterval_Type()
)
cGgsnExtThruputInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtThruputInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtThruputInterval.setDescription("This object indicates the time interval at which the statistics are sampled. The objects cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo in the CISCO-GGSN-MIB represent the configuration values of the intervals.")


class _CGgsnExtThruputLastCollected_Type(Integer32):
    """Custom type cGgsnExtThruputLastCollected based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnExtThruputLastCollected_Type.__name__ = "Integer32"
_CGgsnExtThruputLastCollected_Object = MibTableColumn
cGgsnExtThruputLastCollected = _CGgsnExtThruputLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 2),
    _CGgsnExtThruputLastCollected_Type()
)
cGgsnExtThruputLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtThruputLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtThruputLastCollected.setDescription("This object indicates the delta value between the time when this data is collected and the time it is been retrieved. It means the time elapsed after the previous collection/updation of the data.")
_CGgsnExtUpstreamByteCount_Type = CounterBasedGauge64
_CGgsnExtUpstreamByteCount_Object = MibTableColumn
cGgsnExtUpstreamByteCount = _CGgsnExtUpstreamByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 3),
    _CGgsnExtUpstreamByteCount_Type()
)
cGgsnExtUpstreamByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamByteCount.setDescription("This object indicates the total number of upstream traffic bytes sent in the last sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtDownstreamByteCount_Type = CounterBasedGauge64
_CGgsnExtDownstreamByteCount_Object = MibTableColumn
cGgsnExtDownstreamByteCount = _CGgsnExtDownstreamByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 4),
    _CGgsnExtDownstreamByteCount_Type()
)
cGgsnExtDownstreamByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamByteCount.setDescription("This object indicates the total number of downstream traffic bytes sent in the last sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtUpstreamPktCount_Type = Gauge32
_CGgsnExtUpstreamPktCount_Object = MibTableColumn
cGgsnExtUpstreamPktCount = _CGgsnExtUpstreamPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 5),
    _CGgsnExtUpstreamPktCount_Type()
)
cGgsnExtUpstreamPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnExtUpstreamPktCount.setDescription("This object indicates the number of upstream packets sent in the last sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtDownstreamPktCount_Type = Gauge32
_CGgsnExtDownstreamPktCount_Object = MibTableColumn
cGgsnExtDownstreamPktCount = _CGgsnExtDownstreamPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 13, 1, 6),
    _CGgsnExtDownstreamPktCount_Type()
)
cGgsnExtDownstreamPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnExtDownstreamPktCount.setDescription("This object indicates the number of downstream packets sent in the last sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtPdpNonExistentMsgs_Type = Counter32
_CGgsnExtPdpNonExistentMsgs_Object = MibScalar
cGgsnExtPdpNonExistentMsgs = _CGgsnExtPdpNonExistentMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 14),
    _CGgsnExtPdpNonExistentMsgs_Type()
)
cGgsnExtPdpNonExistentMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtPdpNonExistentMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtPdpNonExistentMsgs.setUnits("messages")
if mibBuilder.loadTexts:
    cGgsnExtPdpNonExistentMsgs.setDescription("This object indicates the total number of PDP non-existent messages sent from the GGSN.")
_CGgsnExtCallRateStatsTable_Object = MibTable
cGgsnExtCallRateStatsTable = _CGgsnExtCallRateStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15)
)
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsTable.setDescription("This table contains the global call rate statistics on this GGSN for a cindicatesonfigurable duration set in cGgsnExtCallRateInterval. When the cGgsnExtCallRateInterval is set to some valid value, the call rate data collections gets started. The call rate data is updated periodically for each expiry of the configured call rate interval to the corresponding objects in the cGgsnExtCallRateStatsTable.")
_CGgsnExtCallRateStatsEntry_Object = MibTableRow
cGgsnExtCallRateStatsEntry = _CGgsnExtCallRateStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15, 1)
)
cGgsnExtCallRateStatsEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtCallRateStatsInterval"),
)
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsEntry.setDescription("An entry(conceptual row) in the 'cGgsnExtCallRateStatsTable'. There will always be a single entry in this table. The entry represents set of global call rate statistics at a given instance of time. The agent creates an entry in this table when there is a valid value set to cGgsnExtCallRateInterval. The agent destroys an entry in this table when the call rate interval cGgsnExtCallRateInterval is unset.")


class _CGgsnExtCallRateStatsInterval_Type(Unsigned32):
    """Custom type cGgsnExtCallRateStatsInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnExtCallRateStatsInterval_Type.__name__ = "Unsigned32"
_CGgsnExtCallRateStatsInterval_Object = MibTableColumn
cGgsnExtCallRateStatsInterval = _CGgsnExtCallRateStatsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15, 1, 1),
    _CGgsnExtCallRateStatsInterval_Type()
)
cGgsnExtCallRateStatsInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtCallRateStatsInterval.setDescription("This object indicates the time interval at which the statistics are sampled. The object cGgsnExtCallRateInterval represents the configuration value of the interval.")


class _CGgsnExtCallRateLastCollected_Type(Unsigned32):
    """Custom type cGgsnExtCallRateLastCollected based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnExtCallRateLastCollected_Type.__name__ = "Unsigned32"
_CGgsnExtCallRateLastCollected_Object = MibTableColumn
cGgsnExtCallRateLastCollected = _CGgsnExtCallRateLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15, 1, 2),
    _CGgsnExtCallRateLastCollected_Type()
)
cGgsnExtCallRateLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtCallRateLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtCallRateLastCollected.setDescription("This object indicates the time elapsed (in minutes) from the time when this data is collected and the time it is been retrieved.")
_CGgsnExtCreatedPDPs_Type = Gauge32
_CGgsnExtCreatedPDPs_Object = MibTableColumn
cGgsnExtCreatedPDPs = _CGgsnExtCreatedPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15, 1, 3),
    _CGgsnExtCreatedPDPs_Type()
)
cGgsnExtCreatedPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtCreatedPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCreatedPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtCreatedPDPs.setDescription("This object indicates the number of PDP contexts created in the last sampling period specified by cGgsnExtCallRateInterval.")
_CGgsnExtDeletedPDPs_Type = Gauge32
_CGgsnExtDeletedPDPs_Object = MibTableColumn
cGgsnExtDeletedPDPs = _CGgsnExtDeletedPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 15, 1, 4),
    _CGgsnExtDeletedPDPs_Type()
)
cGgsnExtDeletedPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtDeletedPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDeletedPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtDeletedPDPs.setDescription("This object indicates the number of PDP contexts deleted in the last sampling period specified by cGgsnExtCallRateInterval.")
_CGgsnExtHistCallRateStatsTable_Object = MibTable
cGgsnExtHistCallRateStatsTable = _CGgsnExtHistCallRateStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16)
)
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateStatsTable.setDescription("This table contains the historical call rate statistics on this GGSN for a configurable duration set in cGgsnExtCallRateInterval.")
_CGgsnExtHistCallRateStatsEntry_Object = MibTableRow
cGgsnExtHistCallRateStatsEntry = _CGgsnExtHistCallRateStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1)
)
cGgsnExtHistCallRateStatsEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtHistCallRateIndex"),
)
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateStatsEntry.setDescription("An entry (conceptual row) in the 'cGgsnExtHistCallRateStatsTable'. Each entry represents a set of historical call rate statistics sampled at different instance of time. The agent creates an entry in to this table at the end of each interval set in cGgsnExtCallRateInterval and the existing entry in the cGgsnExtCallRateStatsTable will be inserted into the history table and the cGgsnExtCallRateStatsTable will be updated with new values. The agent deletes an entry from the table when the call rate history limit indicated by the object cGgsnExtCallRateHistory is reached. The oldest entries will be removed when the limit is reached.")


class _CGgsnExtHistCallRateIndex_Type(Unsigned32):
    """Custom type cGgsnExtHistCallRateIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CGgsnExtHistCallRateIndex_Type.__name__ = "Unsigned32"
_CGgsnExtHistCallRateIndex_Object = MibTableColumn
cGgsnExtHistCallRateIndex = _CGgsnExtHistCallRateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1, 1),
    _CGgsnExtHistCallRateIndex_Type()
)
cGgsnExtHistCallRateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateIndex.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateIndex.setDescription("This object indicates an arbitrary index number which uniquely identifies a history call rate entry in this table.")


class _CGgsnExtHistCallRateInterval_Type(TimeIntervalMin):
    """Custom type cGgsnExtHistCallRateInterval based on TimeIntervalMin"""
    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnExtHistCallRateInterval_Type.__name__ = "TimeIntervalMin"
_CGgsnExtHistCallRateInterval_Object = MibTableColumn
cGgsnExtHistCallRateInterval = _CGgsnExtHistCallRateInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1, 2),
    _CGgsnExtHistCallRateInterval_Type()
)
cGgsnExtHistCallRateInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateInterval.setDescription("This object indicates the time interval for which the statistics are sampled.")
_CGgsnExtHistCallRateLastCollected_Type = TimeStamp
_CGgsnExtHistCallRateLastCollected_Object = MibTableColumn
cGgsnExtHistCallRateLastCollected = _CGgsnExtHistCallRateLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1, 3),
    _CGgsnExtHistCallRateLastCollected_Type()
)
cGgsnExtHistCallRateLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtHistCallRateLastCollected.setDescription("This object represents the time at which this data was collected.")
_CGgsnExtHistCreatedPDPs_Type = Counter32
_CGgsnExtHistCreatedPDPs_Object = MibTableColumn
cGgsnExtHistCreatedPDPs = _CGgsnExtHistCreatedPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1, 4),
    _CGgsnExtHistCreatedPDPs_Type()
)
cGgsnExtHistCreatedPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistCreatedPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistCreatedPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtHistCreatedPDPs.setDescription("This object indicates the historical number of PDP contexts created in a specific sampling period specified by cGgsnExtCallRateInterval.")
_CGgsnExtHistDeletedPDPs_Type = Counter32
_CGgsnExtHistDeletedPDPs_Object = MibTableColumn
cGgsnExtHistDeletedPDPs = _CGgsnExtHistDeletedPDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 16, 1, 5),
    _CGgsnExtHistDeletedPDPs_Type()
)
cGgsnExtHistDeletedPDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistDeletedPDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistDeletedPDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtHistDeletedPDPs.setDescription("This object indicates the historical number of PDP contexts deleted in a specific sampling period specified by cGgsnExtCallRateInterval.")
_CGgsnExtHistThruputStatsTable_Object = MibTable
cGgsnExtHistThruputStatsTable = _CGgsnExtHistThruputStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17)
)
if mibBuilder.loadTexts:
    cGgsnExtHistThruputStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputStatsTable.setDescription("This table contains the historical GTP throughput statistics on this GGSN for a configurable duration set in cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo.")
_CGgsnExtHistThruputStatsEntry_Object = MibTableRow
cGgsnExtHistThruputStatsEntry = _CGgsnExtHistThruputStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1)
)
cGgsnExtHistThruputStatsEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtHistThruputIndex"),
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtHistThruputInterval"),
)
if mibBuilder.loadTexts:
    cGgsnExtHistThruputStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputStatsEntry.setDescription("An entry (conceptual row) in the 'cGgsnExtHistThruputStatsTable'. Each entry represents a a set of historical throughput statistics sampled at different instance of time. The agent creates an entry into this table at the end of each interval set in cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo. The existing entry in the cGgsnExtThruputStatsTable will be inserted into the history table and then the cGgsnExtThruputStatsTable will be will be updated with new values. The agent deletes an entry of this table when the throughput history limit indicated by the object cGgsnExtThruputHistory is reached. The oldest entries will be removed when the limit is reached.")


class _CGgsnExtHistThruputIndex_Type(Unsigned32):
    """Custom type cGgsnExtHistThruputIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CGgsnExtHistThruputIndex_Type.__name__ = "Unsigned32"
_CGgsnExtHistThruputIndex_Object = MibTableColumn
cGgsnExtHistThruputIndex = _CGgsnExtHistThruputIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 1),
    _CGgsnExtHistThruputIndex_Type()
)
cGgsnExtHistThruputIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputIndex.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputIndex.setDescription("This object indicates an arbitray index number which uniquely identify a entry in this table.")


class _CGgsnExtHistThruputInterval_Type(TimeIntervalMin):
    """Custom type cGgsnExtHistThruputInterval based on TimeIntervalMin"""
    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CGgsnExtHistThruputInterval_Type.__name__ = "TimeIntervalMin"
_CGgsnExtHistThruputInterval_Object = MibTableColumn
cGgsnExtHistThruputInterval = _CGgsnExtHistThruputInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 2),
    _CGgsnExtHistThruputInterval_Type()
)
cGgsnExtHistThruputInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputInterval.setDescription("This object indicates the time interval at which the statistics are sampled. The objects cGgsnThruputIntervalOne and cGgsnThruputIntervalTwo in the CISCO-GGSN-MIB represent the configuration values of the intervals.")
_CGgsnExtHistThruputLastCollected_Type = TimeStamp
_CGgsnExtHistThruputLastCollected_Object = MibTableColumn
cGgsnExtHistThruputLastCollected = _CGgsnExtHistThruputLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 3),
    _CGgsnExtHistThruputLastCollected_Type()
)
cGgsnExtHistThruputLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtHistThruputLastCollected.setDescription("This object indicates the time at which this data was collected.")
_CGgsnExtHistUpstreamByteCount_Type = Counter64
_CGgsnExtHistUpstreamByteCount_Object = MibTableColumn
cGgsnExtHistUpstreamByteCount = _CGgsnExtHistUpstreamByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 4),
    _CGgsnExtHistUpstreamByteCount_Type()
)
cGgsnExtHistUpstreamByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamByteCount.setDescription("This object indicates the historical number of upstream traffic bytes sent from GGSN to PDN in a specific sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtHistDownstreamByteCount_Type = Counter64
_CGgsnExtHistDownstreamByteCount_Object = MibTableColumn
cGgsnExtHistDownstreamByteCount = _CGgsnExtHistDownstreamByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 5),
    _CGgsnExtHistDownstreamByteCount_Type()
)
cGgsnExtHistDownstreamByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamByteCount.setDescription("This object indicates the historical number of downstream traffic bytes sent from PDN to GGSN in a specific sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtHistUpstreamPktCount_Type = Counter32
_CGgsnExtHistUpstreamPktCount_Object = MibTableColumn
cGgsnExtHistUpstreamPktCount = _CGgsnExtHistUpstreamPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 6),
    _CGgsnExtHistUpstreamPktCount_Type()
)
cGgsnExtHistUpstreamPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnExtHistUpstreamPktCount.setDescription("This object indicates the historical number of upstream packets sent in a specific sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtHistDownstreamPktCount_Type = Counter32
_CGgsnExtHistDownstreamPktCount_Object = MibTableColumn
cGgsnExtHistDownstreamPktCount = _CGgsnExtHistDownstreamPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 17, 1, 7),
    _CGgsnExtHistDownstreamPktCount_Type()
)
cGgsnExtHistDownstreamPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cGgsnExtHistDownstreamPktCount.setDescription("This object represents the historical number of downstream packets sent in a specific sampling period specified by cGgsnExtThruputInterval.")
_CGgsnExtSubscriberTable_Object = MibTable
cGgsnExtSubscriberTable = _CGgsnExtSubscriberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18)
)
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTable.setDescription("This table contains the details of the subscribers connected to the GGSN.")
_CGgsnExtSubscriberEntry_Object = MibTableRow
cGgsnExtSubscriberEntry = _CGgsnExtSubscriberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1)
)
cGgsnExtSubscriberEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMsisdn"),
)
if mibBuilder.loadTexts:
    cGgsnExtSubscriberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberEntry.setDescription("An entry (conceptual row) in the cGgsnExtSubscriberTable. The agent creates an entry into this table when a new PDP is created in GGSN in response to the create request from SGSN. The agent destroys an entry of this table when a PDP is deleted in GGSN.")


class _CGgsnExtSubscriberMsisdn_Type(SnmpAdminString):
    """Custom type cGgsnExtSubscriberMsisdn based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CGgsnExtSubscriberMsisdn_Type.__name__ = "SnmpAdminString"
_CGgsnExtSubscriberMsisdn_Object = MibTableColumn
cGgsnExtSubscriberMsisdn = _CGgsnExtSubscriberMsisdn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 1),
    _CGgsnExtSubscriberMsisdn_Type()
)
cGgsnExtSubscriberMsisdn.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMsisdn.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMsisdn.setDescription("This object indicates a human readable string representing the Mobile Subscriber ISDN (MSISDN) value of the subscriber.")


class _CGgsnExtSubscriberTid_Type(SnmpAdminString):
    """Custom type cGgsnExtSubscriberTid based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 18),
    )


_CGgsnExtSubscriberTid_Type.__name__ = "SnmpAdminString"
_CGgsnExtSubscriberTid_Object = MibTableColumn
cGgsnExtSubscriberTid = _CGgsnExtSubscriberTid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 2),
    _CGgsnExtSubscriberTid_Type()
)
cGgsnExtSubscriberTid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTid.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTid.setDescription("This object indicates a human readable string representing the Tunnel identifier of the Subscriber/PDP context in GGSN.")
_CGgsnExtSubscriberMSAddrType_Type = InetAddressType
_CGgsnExtSubscriberMSAddrType_Object = MibTableColumn
cGgsnExtSubscriberMSAddrType = _CGgsnExtSubscriberMSAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 3),
    _CGgsnExtSubscriberMSAddrType_Type()
)
cGgsnExtSubscriberMSAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMSAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMSAddrType.setDescription("This object indicates the address type of the object cGgsnExtSubscriberMSAddr.")
_CGgsnExtSubscriberMSAddr_Type = InetAddress
_CGgsnExtSubscriberMSAddr_Object = MibTableColumn
cGgsnExtSubscriberMSAddr = _CGgsnExtSubscriberMSAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 4),
    _CGgsnExtSubscriberMSAddr_Type()
)
cGgsnExtSubscriberMSAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMSAddr.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMSAddr.setDescription("This object indicates the inet address of the Subscriber.")


class _CGgsnExtSubscriberSource_Type(Integer32):
    """Custom type cGgsnExtSubscriberSource based on Integer32"""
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
        *(("pdpAddrSrcNone", 1),
          ("pdpAddrSrcStatic", 2),
          ("pdpAddrSrcLocalPool", 3),
          ("pdpAddrSrcRadius", 4),
          ("pdpAddrSrcDhcp", 5),
          ("pdpAddrSrcIpcp", 6))
    )


_CGgsnExtSubscriberSource_Type.__name__ = "Integer32"
_CGgsnExtSubscriberSource_Object = MibTableColumn
cGgsnExtSubscriberSource = _CGgsnExtSubscriberSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 5),
    _CGgsnExtSubscriberSource_Type()
)
cGgsnExtSubscriberSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSource.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSource.setDescription("This object indicates the source from which the IP addr for the subscriber is assigned. pdpAddrSrcNone - None pdpAddrSrcStatic - static address specified by the MS pdpAddrSrcLocalPool - from the local pool pdpAddrSrcRadius - from Radius server pdpAddrSrcDhcp - from DHCP server pdpAddrSrcIpcp - from Ipcp")
_CGgsnExtSubscriberSGSNAddrType_Type = InetAddressType
_CGgsnExtSubscriberSGSNAddrType_Object = MibTableColumn
cGgsnExtSubscriberSGSNAddrType = _CGgsnExtSubscriberSGSNAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 6),
    _CGgsnExtSubscriberSGSNAddrType_Type()
)
cGgsnExtSubscriberSGSNAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSGSNAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSGSNAddrType.setDescription("This object indicates the address type of the object cGgsnExtSubscriberSGSNAddr.")
_CGgsnExtSubscriberSGSNAddr_Type = InetAddress
_CGgsnExtSubscriberSGSNAddr_Object = MibTableColumn
cGgsnExtSubscriberSGSNAddr = _CGgsnExtSubscriberSGSNAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 7),
    _CGgsnExtSubscriberSGSNAddr_Type()
)
cGgsnExtSubscriberSGSNAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSGSNAddr.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberSGSNAddr.setDescription("This object indicates the Inet address of the subscriber's SGSN.")


class _CGgsnExtSubscriberAPN_Type(SnmpAdminString):
    """Custom type cGgsnExtSubscriberAPN based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CGgsnExtSubscriberAPN_Type.__name__ = "SnmpAdminString"
_CGgsnExtSubscriberAPN_Object = MibTableColumn
cGgsnExtSubscriberAPN = _CGgsnExtSubscriberAPN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 18, 1, 8),
    _CGgsnExtSubscriberAPN_Type()
)
cGgsnExtSubscriberAPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberAPN.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberAPN.setDescription("This object indicates a human readable string representing the access point name in GGSN to which the subscriber is connected.")
_CGgsnExtTotalCreatedv4v6Pdps_Type = Counter32
_CGgsnExtTotalCreatedv4v6Pdps_Object = MibScalar
cGgsnExtTotalCreatedv4v6Pdps = _CGgsnExtTotalCreatedv4v6Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 19),
    _CGgsnExtTotalCreatedv4v6Pdps_Type()
)
cGgsnExtTotalCreatedv4v6Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTotalCreatedv4v6Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTotalCreatedv4v6Pdps.setDescription("This object represents the total number of successfully created IPv4v6 PDP contexts. The counter is incremented whenever a IPv4v6 PDP contexts is created. This includes static, dynamic, IP, PPP PDPs.")
_CGgsnExtTotalDeletedv4v6Pdps_Type = Counter32
_CGgsnExtTotalDeletedv4v6Pdps_Object = MibScalar
cGgsnExtTotalDeletedv4v6Pdps = _CGgsnExtTotalDeletedv4v6Pdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 20),
    _CGgsnExtTotalDeletedv4v6Pdps_Type()
)
cGgsnExtTotalDeletedv4v6Pdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTotalDeletedv4v6Pdps.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTotalDeletedv4v6Pdps.setDescription("This object represents the total number of IPv4v6 PDP contexts deleted. The counter is incremented whenever a IPv4v6 PDP contexts is deleted. This includes static, dynamic, IP, PPP PDPs.")
_CiscoGgsnExtTraceStatistics_ObjectIdentity = ObjectIdentity
ciscoGgsnExtTraceStatistics = _CiscoGgsnExtTraceStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21)
)
_CGgsnExtTraceActivatedSessions_Type = Counter32
_CGgsnExtTraceActivatedSessions_Object = MibScalar
cGgsnExtTraceActivatedSessions = _CGgsnExtTraceActivatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 1),
    _CGgsnExtTraceActivatedSessions_Type()
)
cGgsnExtTraceActivatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceActivatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceActivatedSessions.setDescription("This object represents the total number of sessions for which trace has been activated.")
_CGgsnExtTraceSignalActivations_Type = Counter32
_CGgsnExtTraceSignalActivations_Object = MibScalar
cGgsnExtTraceSignalActivations = _CGgsnExtTraceSignalActivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 2),
    _CGgsnExtTraceSignalActivations_Type()
)
cGgsnExtTraceSignalActivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalActivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalActivations.setDescription("This object represents the total number of sessions initiated trace with signaling activations.")
_CGgsnExtTraceMgmtActivations_Type = Counter32
_CGgsnExtTraceMgmtActivations_Object = MibScalar
cGgsnExtTraceMgmtActivations = _CGgsnExtTraceMgmtActivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 3),
    _CGgsnExtTraceMgmtActivations_Type()
)
cGgsnExtTraceMgmtActivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtActivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtActivations.setDescription("This object represents the total number of sessions initiated trace with management interface activations.")
_CGgsnExtTraceNewSesActivations_Type = Counter32
_CGgsnExtTraceNewSesActivations_Object = MibScalar
cGgsnExtTraceNewSesActivations = _CGgsnExtTraceNewSesActivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 4),
    _CGgsnExtTraceNewSesActivations_Type()
)
cGgsnExtTraceNewSesActivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceNewSesActivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceNewSesActivations.setDescription("This object represents the total number of traces initiated for new sessions.")
_CGgsnExtTraceActSesActivations_Type = Counter32
_CGgsnExtTraceActSesActivations_Object = MibScalar
cGgsnExtTraceActSesActivations = _CGgsnExtTraceActSesActivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 5),
    _CGgsnExtTraceActSesActivations_Type()
)
cGgsnExtTraceActSesActivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceActSesActivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceActSesActivations.setDescription("This object represents the total number of traces initiated for existing sessions.")
_CGgsnExtTraceSignalActivFailures_Type = Counter32
_CGgsnExtTraceSignalActivFailures_Object = MibScalar
cGgsnExtTraceSignalActivFailures = _CGgsnExtTraceSignalActivFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 6),
    _CGgsnExtTraceSignalActivFailures_Type()
)
cGgsnExtTraceSignalActivFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalActivFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalActivFailures.setDescription("This object represents the total number of sessions that failed to initiate trace by signaling activations.")
_CGgsnExtTraceMgmtActivFailures_Type = Counter32
_CGgsnExtTraceMgmtActivFailures_Object = MibScalar
cGgsnExtTraceMgmtActivFailures = _CGgsnExtTraceMgmtActivFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 7),
    _CGgsnExtTraceMgmtActivFailures_Type()
)
cGgsnExtTraceMgmtActivFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtActivFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtActivFailures.setDescription("This object represents the total number of sessions that failed to initiate trace by management interface activations.")
_CGgsnExtTraceDeactivatedSessions_Type = Counter32
_CGgsnExtTraceDeactivatedSessions_Object = MibScalar
cGgsnExtTraceDeactivatedSessions = _CGgsnExtTraceDeactivatedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 8),
    _CGgsnExtTraceDeactivatedSessions_Type()
)
cGgsnExtTraceDeactivatedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceDeactivatedSessions.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceDeactivatedSessions.setDescription("This object represents the total number of sessions that deactivated traces.")
_CGgsnExtTraceSignalDeactivations_Type = Counter32
_CGgsnExtTraceSignalDeactivations_Object = MibScalar
cGgsnExtTraceSignalDeactivations = _CGgsnExtTraceSignalDeactivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 9),
    _CGgsnExtTraceSignalDeactivations_Type()
)
cGgsnExtTraceSignalDeactivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalDeactivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalDeactivations.setDescription("This object represents the total number of signaling initiated deactivation of traces.")
_CGgsnExtTraceMgmtDeactivations_Type = Counter32
_CGgsnExtTraceMgmtDeactivations_Object = MibScalar
cGgsnExtTraceMgmtDeactivations = _CGgsnExtTraceMgmtDeactivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 10),
    _CGgsnExtTraceMgmtDeactivations_Type()
)
cGgsnExtTraceMgmtDeactivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtDeactivations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtDeactivations.setDescription("This object represents the total number of management initiated deactivation of traces.")
_CGgsnExtTraceSignalDeactivFailures_Type = Counter32
_CGgsnExtTraceSignalDeactivFailures_Object = MibScalar
cGgsnExtTraceSignalDeactivFailures = _CGgsnExtTraceSignalDeactivFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 11),
    _CGgsnExtTraceSignalDeactivFailures_Type()
)
cGgsnExtTraceSignalDeactivFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalDeactivFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceSignalDeactivFailures.setDescription("This object represents the total number of sessions that failed to deactivate trace by signaling initiated deactivations.")
_CGgsnExtTraceMgmtDeactivFailures_Type = Counter32
_CGgsnExtTraceMgmtDeactivFailures_Object = MibScalar
cGgsnExtTraceMgmtDeactivFailures = _CGgsnExtTraceMgmtDeactivFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 21, 12),
    _CGgsnExtTraceMgmtDeactivFailures_Type()
)
cGgsnExtTraceMgmtDeactivFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtDeactivFailures.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceMgmtDeactivFailures.setDescription("This object represents the total number of sessions that failed to deactivate trace by management initiated deactivations.")
_CiscoGgsnExtTraceXmlStatistics_ObjectIdentity = ObjectIdentity
ciscoGgsnExtTraceXmlStatistics = _CiscoGgsnExtTraceXmlStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22)
)
_CGgsnExtTraceTotalXmlFiles_Type = Counter32
_CGgsnExtTraceTotalXmlFiles_Object = MibScalar
cGgsnExtTraceTotalXmlFiles = _CGgsnExtTraceTotalXmlFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 1),
    _CGgsnExtTraceTotalXmlFiles_Type()
)
cGgsnExtTraceTotalXmlFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceTotalXmlFiles.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceTotalXmlFiles.setDescription("This object represents the total number of XML traced files.")
_CGgsnExtTraceTotalXmlFailNotifFiles_Type = Counter32
_CGgsnExtTraceTotalXmlFailNotifFiles_Object = MibScalar
cGgsnExtTraceTotalXmlFailNotifFiles = _CGgsnExtTraceTotalXmlFailNotifFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 2),
    _CGgsnExtTraceTotalXmlFailNotifFiles_Type()
)
cGgsnExtTraceTotalXmlFailNotifFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceTotalXmlFailNotifFiles.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceTotalXmlFailNotifFiles.setDescription("This object represents the total number of XML trace notification failed files.")
_CGgsnExtTraceXmlFileTransSucc_Type = Counter32
_CGgsnExtTraceXmlFileTransSucc_Object = MibScalar
cGgsnExtTraceXmlFileTransSucc = _CGgsnExtTraceXmlFileTransSucc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 3),
    _CGgsnExtTraceXmlFileTransSucc_Type()
)
cGgsnExtTraceXmlFileTransSucc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSucc.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSucc.setDescription("This object represents the total number of successful XML file transfers.")
_CGgsnExtTraceXmlFileTransPri_Type = Counter32
_CGgsnExtTraceXmlFileTransPri_Object = MibScalar
cGgsnExtTraceXmlFileTransPri = _CGgsnExtTraceXmlFileTransPri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 4),
    _CGgsnExtTraceXmlFileTransPri_Type()
)
cGgsnExtTraceXmlFileTransPri.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransPri.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransPri.setDescription("This object represents the number of XML file transferred to the primary trace collection entity.")
_CGgsnExtTraceXmlFileTransSec_Type = Counter32
_CGgsnExtTraceXmlFileTransSec_Object = MibScalar
cGgsnExtTraceXmlFileTransSec = _CGgsnExtTraceXmlFileTransSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 5),
    _CGgsnExtTraceXmlFileTransSec_Type()
)
cGgsnExtTraceXmlFileTransSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSec.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSec.setDescription("This object represents the number of XML file transferred to the secondary trace collection entity.")
_CGgsnExtTraceXmlFileTotalTransFails_Type = Counter32
_CGgsnExtTraceXmlFileTotalTransFails_Object = MibScalar
cGgsnExtTraceXmlFileTotalTransFails = _CGgsnExtTraceXmlFileTotalTransFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 6),
    _CGgsnExtTraceXmlFileTotalTransFails_Type()
)
cGgsnExtTraceXmlFileTotalTransFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTotalTransFails.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTotalTransFails.setDescription("This object represents the total number of failed XML file transfers.")
_CGgsnExtTraceXmlFileTransPriFails_Type = Counter32
_CGgsnExtTraceXmlFileTransPriFails_Object = MibScalar
cGgsnExtTraceXmlFileTransPriFails = _CGgsnExtTraceXmlFileTransPriFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 7),
    _CGgsnExtTraceXmlFileTransPriFails_Type()
)
cGgsnExtTraceXmlFileTransPriFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransPriFails.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransPriFails.setDescription("This object represents the total number of failed XML file transfers to the primary trace collection entity.")
_CGgsnExtTraceXmlFileTransRetries_Type = Counter32
_CGgsnExtTraceXmlFileTransRetries_Object = MibScalar
cGgsnExtTraceXmlFileTransRetries = _CGgsnExtTraceXmlFileTransRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 8),
    _CGgsnExtTraceXmlFileTransRetries_Type()
)
cGgsnExtTraceXmlFileTransRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransRetries.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransRetries.setDescription("This object represents the total number of XML file transfer retries made to the trace collection entity.")
_CGgsnExtTraceXmlFileTransSecFails_Type = Counter32
_CGgsnExtTraceXmlFileTransSecFails_Object = MibScalar
cGgsnExtTraceXmlFileTransSecFails = _CGgsnExtTraceXmlFileTransSecFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 22, 9),
    _CGgsnExtTraceXmlFileTransSecFails_Type()
)
cGgsnExtTraceXmlFileTransSecFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSecFails.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlFileTransSecFails.setDescription("This object represents the number of failed XML file transfers to the secondary trace collection entity.")
_CGgsnExtConditionalIEMissingMsgs_Type = Counter32
_CGgsnExtConditionalIEMissingMsgs_Object = MibScalar
cGgsnExtConditionalIEMissingMsgs = _CGgsnExtConditionalIEMissingMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 23),
    _CGgsnExtConditionalIEMissingMsgs_Type()
)
cGgsnExtConditionalIEMissingMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtConditionalIEMissingMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtConditionalIEMissingMsgs.setDescription("This object represents the total number of response messages sent with the cause code of conditional IE missing.")
_CGgsnExtInvalidReplyPeerMsgs_Type = Counter32
_CGgsnExtInvalidReplyPeerMsgs_Object = MibScalar
cGgsnExtInvalidReplyPeerMsgs = _CGgsnExtInvalidReplyPeerMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 1, 24),
    _CGgsnExtInvalidReplyPeerMsgs_Type()
)
cGgsnExtInvalidReplyPeerMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtInvalidReplyPeerMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtInvalidReplyPeerMsgs.setDescription("This object represents the total number of response messages sent with cause code of invalid reply from peers.")
_CiscoGgsnExtConfigurations_ObjectIdentity = ObjectIdentity
ciscoGgsnExtConfigurations = _CiscoGgsnExtConfigurations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2)
)


class _CGgsnExtAaaAccountInterPeriod_Type(Unsigned32):
    """Custom type cGgsnExtAaaAccountInterPeriod based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(15, 71582),
    )


_CGgsnExtAaaAccountInterPeriod_Type.__name__ = "Unsigned32"
_CGgsnExtAaaAccountInterPeriod_Object = MibScalar
cGgsnExtAaaAccountInterPeriod = _CGgsnExtAaaAccountInterPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 1),
    _CGgsnExtAaaAccountInterPeriod_Type()
)
cGgsnExtAaaAccountInterPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtAaaAccountInterPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtAaaAccountInterPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtAaaAccountInterPeriod.setDescription("This object specifies the global periodic accounting timer interval value. When this object is set to a value, 'interim' type accounting records will be sent at the specified interval for the PDP contexts.")


class _CGgsnExtDfpCpuLoad_Type(Unsigned32):
    """Custom type cGgsnExtDfpCpuLoad based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(10, 75),
    )


_CGgsnExtDfpCpuLoad_Type.__name__ = "Unsigned32"
_CGgsnExtDfpCpuLoad_Object = MibScalar
cGgsnExtDfpCpuLoad = _CGgsnExtDfpCpuLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 2),
    _CGgsnExtDfpCpuLoad_Type()
)
cGgsnExtDfpCpuLoad.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtDfpCpuLoad.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDfpCpuLoad.setDescription("This object specifies the value of the CPU load to be included in the DFP weight calculation.")


class _CGgsnExtDfpMemLoad_Type(Unsigned32):
    """Custom type cGgsnExtDfpMemLoad based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(10, 75),
    )


_CGgsnExtDfpMemLoad_Type.__name__ = "Unsigned32"
_CGgsnExtDfpMemLoad_Object = MibScalar
cGgsnExtDfpMemLoad = _CGgsnExtDfpMemLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 3),
    _CGgsnExtDfpMemLoad_Type()
)
cGgsnExtDfpMemLoad.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtDfpMemLoad.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtDfpMemLoad.setDescription("This object specifies the value of the Memory Load to be included in the DFP weight calculation.")


class _CGgsnExtThruputHistory_Type(Unsigned32):
    """Custom type cGgsnExtThruputHistory based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 100),
    )


_CGgsnExtThruputHistory_Type.__name__ = "Unsigned32"
_CGgsnExtThruputHistory_Object = MibScalar
cGgsnExtThruputHistory = _CGgsnExtThruputHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 4),
    _CGgsnExtThruputHistory_Type()
)
cGgsnExtThruputHistory.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtThruputHistory.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputHistory.setDescription("This object specifies the number of throughput history entries to be maintained in the cGgsnExtHistThruputStatsTable.")


class _CGgsnExtCallRateInterval_Type(TimeIntervalMin):
    """Custom type cGgsnExtCallRateInterval based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CGgsnExtCallRateInterval_Type.__name__ = "TimeIntervalMin"
_CGgsnExtCallRateInterval_Object = MibScalar
cGgsnExtCallRateInterval = _CGgsnExtCallRateInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 5),
    _CGgsnExtCallRateInterval_Type()
)
cGgsnExtCallRateInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtCallRateInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cGgsnExtCallRateInterval.setDescription("This object specifies the interval at which the call rate statistics needs to be collected in GGSN. When this object is set to a valid value, the call rate statistics are collected for the interval and updated in cGgsnExtCallRateStatsTable every time the interval expires. When the object is set to 0, the call rate statistics will not be collected.")


class _CGgsnExtCallRateHistory_Type(Unsigned32):
    """Custom type cGgsnExtCallRateHistory based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CGgsnExtCallRateHistory_Type.__name__ = "Unsigned32"
_CGgsnExtCallRateHistory_Object = MibScalar
cGgsnExtCallRateHistory = _CGgsnExtCallRateHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 6),
    _CGgsnExtCallRateHistory_Type()
)
cGgsnExtCallRateHistory.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtCallRateHistory.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtCallRateHistory.setDescription("This object specifies the number of callrate history be maintained in the cGgsnExtHistCallRateStatsTable.")


class _CGgsnExtPrepaidStandAlone_Type(TruthValue):
    """Custom type cGgsnExtPrepaidStandAlone based on TruthValue"""
    defaultValue = 2


_CGgsnExtPrepaidStandAlone_Type.__name__ = "TruthValue"
_CGgsnExtPrepaidStandAlone_Object = MibScalar
cGgsnExtPrepaidStandAlone = _CGgsnExtPrepaidStandAlone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 7),
    _CGgsnExtPrepaidStandAlone_Type()
)
cGgsnExtPrepaidStandAlone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtPrepaidStandAlone.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtPrepaidStandAlone.setDescription("This object specifies whether GGSN can function as a standalone entity for prepaid quota management and enforcement. If the value of this object is 'true' then GGSN can function as a stand alone entity for prepaid quota management and enforcement. If the value of this object is set to 'false' then GGSN will depend on CSG2 for prepaid quota management and enforcement.")


class _CGgsnExtRedundancyEnabled_Type(TruthValue):
    """Custom type cGgsnExtRedundancyEnabled based on TruthValue"""
    defaultValue = 2


_CGgsnExtRedundancyEnabled_Type.__name__ = "TruthValue"
_CGgsnExtRedundancyEnabled_Object = MibScalar
cGgsnExtRedundancyEnabled = _CGgsnExtRedundancyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 8),
    _CGgsnExtRedundancyEnabled_Type()
)
cGgsnExtRedundancyEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtRedundancyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtRedundancyEnabled.setDescription("This object is used to enable redundancy for GGSN.")


class _CGgsnExtChargSyncWindowSvcSeqnum_Type(Unsigned32):
    """Custom type cGgsnExtChargSyncWindowSvcSeqnum based on Unsigned32"""
    defaultValue = 50

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_CGgsnExtChargSyncWindowSvcSeqnum_Type.__name__ = "Unsigned32"
_CGgsnExtChargSyncWindowSvcSeqnum_Object = MibScalar
cGgsnExtChargSyncWindowSvcSeqnum = _CGgsnExtChargSyncWindowSvcSeqnum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 9),
    _CGgsnExtChargSyncWindowSvcSeqnum_Type()
)
cGgsnExtChargSyncWindowSvcSeqnum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtChargSyncWindowSvcSeqnum.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtChargSyncWindowSvcSeqnum.setDescription("This object specifies sync window size of the local sequence number. This object can assign value only when redundancy(cGgsnExtRedundancyEnabled) is enabled.")


class _CGgsnExtChargSyncWindowCdrSeqnum_Type(Unsigned32):
    """Custom type cGgsnExtChargSyncWindowCdrSeqnum based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CGgsnExtChargSyncWindowCdrSeqnum_Type.__name__ = "Unsigned32"
_CGgsnExtChargSyncWindowCdrSeqnum_Object = MibScalar
cGgsnExtChargSyncWindowCdrSeqnum = _CGgsnExtChargSyncWindowCdrSeqnum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 10),
    _CGgsnExtChargSyncWindowCdrSeqnum_Type()
)
cGgsnExtChargSyncWindowCdrSeqnum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtChargSyncWindowCdrSeqnum.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtChargSyncWindowCdrSeqnum.setDescription("This object specifies sync window size of the CDR record sequence number. This object can assign value only when redundancy(cGgsnExtRedundancyEnabled)is enabled.")


class _CGgsnExtChargSynWindowGtppSeqnum_Type(Unsigned32):
    """Custom type cGgsnExtChargSynWindowGtppSeqnum based on Unsigned32"""
    defaultValue = 10000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 65535),
    )


_CGgsnExtChargSynWindowGtppSeqnum_Type.__name__ = "Unsigned32"
_CGgsnExtChargSynWindowGtppSeqnum_Object = MibScalar
cGgsnExtChargSynWindowGtppSeqnum = _CGgsnExtChargSynWindowGtppSeqnum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 11),
    _CGgsnExtChargSynWindowGtppSeqnum_Type()
)
cGgsnExtChargSynWindowGtppSeqnum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtChargSynWindowGtppSeqnum.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtChargSynWindowGtppSeqnum.setDescription("This object specifies sync window size of the GTP packet sequence number. This object can assign value only when redundancy(cGgsnExtRedundancyEnabled)is enabled.")


class _CGgsnExtTraceBufferLimit_Type(Unsigned32):
    """Custom type cGgsnExtTraceBufferLimit based on Unsigned32"""
    defaultValue = 3000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2000, 10000),
    )


_CGgsnExtTraceBufferLimit_Type.__name__ = "Unsigned32"
_CGgsnExtTraceBufferLimit_Object = MibScalar
cGgsnExtTraceBufferLimit = _CGgsnExtTraceBufferLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 12),
    _CGgsnExtTraceBufferLimit_Type()
)
cGgsnExtTraceBufferLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtTraceBufferLimit.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceBufferLimit.setUnits("Bytes")
if mibBuilder.loadTexts:
    cGgsnExtTraceBufferLimit.setDescription("This object defines buffer limit when tracing is active for a subscriber.")


class _CGgsnExtTraceXmlTransferInterval_Type(Unsigned32):
    """Custom type cGgsnExtTraceXmlTransferInterval based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CGgsnExtTraceXmlTransferInterval_Type.__name__ = "Unsigned32"
_CGgsnExtTraceXmlTransferInterval_Object = MibScalar
cGgsnExtTraceXmlTransferInterval = _CGgsnExtTraceXmlTransferInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 13),
    _CGgsnExtTraceXmlTransferInterval_Type()
)
cGgsnExtTraceXmlTransferInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlTransferInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlTransferInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnExtTraceXmlTransferInterval.setDescription("This object defines the trace XML file transfer interval when tracing is active for a subscriber.")
_CGgsnExtSubscriberTraceProfileTable_Object = MibTable
cGgsnExtSubscriberTraceProfileTable = _CGgsnExtSubscriberTraceProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14)
)
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceProfileTable.setDescription("This table contains a list of subscriber trace profiles configured on this gateway. The SNMP entity adds a conceptual row(s) to this table when the user configures a trace profile. The SNMP entity deletes a conceptual row(s) from this table when the user removes the trace profile. The SNMP entity modifies the conceptual row when the user changes any trace parameters of the profile.")
_CGgsnExtSubscriberTraceProfileEntry_Object = MibTableRow
cGgsnExtSubscriberTraceProfileEntry = _CGgsnExtSubscriberTraceProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1)
)
cGgsnExtSubscriberTraceProfileEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtTraceProfile"),
)
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceProfileEntry.setDescription("Each entry in this table contains a set of trace parameter needed for tracing a subscriber.")


class _CGgsnExtTraceProfile_Type(SnmpAdminString):
    """Custom type cGgsnExtTraceProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_CGgsnExtTraceProfile_Type.__name__ = "SnmpAdminString"
_CGgsnExtTraceProfile_Object = MibTableColumn
cGgsnExtTraceProfile = _CGgsnExtTraceProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 1),
    _CGgsnExtTraceProfile_Type()
)
cGgsnExtTraceProfile.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtTraceProfile.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceProfile.setDescription("This object represents the subscriber trace policy name and it uniquely identifies a subscriber trace policy.")
_CGgsnExtTracePrimaryUrl_Type = DisplayString
_CGgsnExtTracePrimaryUrl_Object = MibTableColumn
cGgsnExtTracePrimaryUrl = _CGgsnExtTracePrimaryUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 2),
    _CGgsnExtTracePrimaryUrl_Type()
)
cGgsnExtTracePrimaryUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnExtTracePrimaryUrl.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTracePrimaryUrl.setDescription("This object represents the primary URL to which the subscriber trace information needs to be transferred when the trace activated user anchors to the gateway.")
_CGgsnExtTraceSecondaryUrl_Type = DisplayString
_CGgsnExtTraceSecondaryUrl_Object = MibTableColumn
cGgsnExtTraceSecondaryUrl = _CGgsnExtTraceSecondaryUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 3),
    _CGgsnExtTraceSecondaryUrl_Type()
)
cGgsnExtTraceSecondaryUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnExtTraceSecondaryUrl.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceSecondaryUrl.setDescription("This object represents the secondary URL to which the subscriber trace information needs to be transferred when the primary URL is unreachable and the trace activated user anchors to the gateway.")


class _CGgsnExtTraceInfoTxFailRetry_Type(Unsigned32):
    """Custom type cGgsnExtTraceInfoTxFailRetry based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CGgsnExtTraceInfoTxFailRetry_Type.__name__ = "Unsigned32"
_CGgsnExtTraceInfoTxFailRetry_Object = MibTableColumn
cGgsnExtTraceInfoTxFailRetry = _CGgsnExtTraceInfoTxFailRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 4),
    _CGgsnExtTraceInfoTxFailRetry_Type()
)
cGgsnExtTraceInfoTxFailRetry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnExtTraceInfoTxFailRetry.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceInfoTxFailRetry.setDescription("This object represents the number of times the gateway will retry to transfer the trace information in case of failure.")


class _CGgsnExtTraceInfoTxFailRetryInterval_Type(Unsigned32):
    """Custom type cGgsnExtTraceInfoTxFailRetryInterval based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 180),
    )


_CGgsnExtTraceInfoTxFailRetryInterval_Type.__name__ = "Unsigned32"
_CGgsnExtTraceInfoTxFailRetryInterval_Object = MibTableColumn
cGgsnExtTraceInfoTxFailRetryInterval = _CGgsnExtTraceInfoTxFailRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 5),
    _CGgsnExtTraceInfoTxFailRetryInterval_Type()
)
cGgsnExtTraceInfoTxFailRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnExtTraceInfoTxFailRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceInfoTxFailRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cGgsnExtTraceInfoTxFailRetryInterval.setDescription("This object represents the time interval between ever retry to transfer the trace information in case of failure.")
_CGgsnExtTraceRowStatus_Type = RowStatus
_CGgsnExtTraceRowStatus_Object = MibTableColumn
cGgsnExtTraceRowStatus = _CGgsnExtTraceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 2, 14, 1, 6),
    _CGgsnExtTraceRowStatus_Type()
)
cGgsnExtTraceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cGgsnExtTraceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")
_CiscoGgsnExtStatus_ObjectIdentity = ObjectIdentity
ciscoGgsnExtStatus = _CiscoGgsnExtStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3)
)
_CGgsnExtGtpPppRegenCreatedIntfs_Type = Gauge32
_CGgsnExtGtpPppRegenCreatedIntfs_Object = MibScalar
cGgsnExtGtpPppRegenCreatedIntfs = _CGgsnExtGtpPppRegenCreatedIntfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 1),
    _CGgsnExtGtpPppRegenCreatedIntfs_Type()
)
cGgsnExtGtpPppRegenCreatedIntfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtGtpPppRegenCreatedIntfs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtGtpPppRegenCreatedIntfs.setDescription("This object represents the number of device specific interface constructs created for association with PPP-Regen PDP contexts.")
_CGgsnExtGtpDtActivePDPs_Type = Gauge32
_CGgsnExtGtpDtActivePDPs_Object = MibScalar
cGgsnExtGtpDtActivePDPs = _CGgsnExtGtpDtActivePDPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 2),
    _CGgsnExtGtpDtActivePDPs_Type()
)
cGgsnExtGtpDtActivePDPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtGtpDtActivePDPs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtGtpDtActivePDPs.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtGtpDtActivePDPs.setDescription("This object represents the number of active PDP contexts with Direct tunnel enabled.")
_CGgsnExtActivatedMs_Type = Gauge32
_CGgsnExtActivatedMs_Object = MibScalar
cGgsnExtActivatedMs = _CGgsnExtActivatedMs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 3),
    _CGgsnExtActivatedMs_Type()
)
cGgsnExtActivatedMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtActivatedMs.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtActivatedMs.setDescription("This object indicates the current number of Mobile Stations with active PDP contexts.")
_CGgsnExtActivatedv4v6Gtpv0Pdp_Type = Gauge32
_CGgsnExtActivatedv4v6Gtpv0Pdp_Object = MibScalar
cGgsnExtActivatedv4v6Gtpv0Pdp = _CGgsnExtActivatedv4v6Gtpv0Pdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 4),
    _CGgsnExtActivatedv4v6Gtpv0Pdp_Type()
)
cGgsnExtActivatedv4v6Gtpv0Pdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv0Pdp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv0Pdp.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv0Pdp.setDescription("This object represents the current number of active GTPv0 IPv4v6 PDP contexts.")
_CGgsnExtActivatedv4v6Gtpv1Pdp_Type = Gauge32
_CGgsnExtActivatedv4v6Gtpv1Pdp_Object = MibScalar
cGgsnExtActivatedv4v6Gtpv1Pdp = _CGgsnExtActivatedv4v6Gtpv1Pdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 5),
    _CGgsnExtActivatedv4v6Gtpv1Pdp_Type()
)
cGgsnExtActivatedv4v6Gtpv1Pdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv1Pdp.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv1Pdp.setUnits("PDP Context")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6Gtpv1Pdp.setDescription("This object represents the current number of active GTPv1 IPv4v6 PDP contexts.")
_CGgsnExtActivatedv4v6MobileStations_Type = Gauge32
_CGgsnExtActivatedv4v6MobileStations_Object = MibScalar
cGgsnExtActivatedv4v6MobileStations = _CGgsnExtActivatedv4v6MobileStations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 6),
    _CGgsnExtActivatedv4v6MobileStations_Type()
)
cGgsnExtActivatedv4v6MobileStations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6MobileStations.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtActivatedv4v6MobileStations.setDescription("This object represents the current number of mobile stations with active IPv4v6 PDP contexts.")
_CiscoGgsnExtTraceStatusTable_Object = MibTable
ciscoGgsnExtTraceStatusTable = _CiscoGgsnExtTraceStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7)
)
if mibBuilder.loadTexts:
    ciscoGgsnExtTraceStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGgsnExtTraceStatusTable.setDescription("This table contains a list of subscribers and their tracing status on this gateway. The SNMP entity adds a conceptual row(s) to this table when a trace is begun for a subscriber. The SNMP entity deletes a conceptual row(s) from this table when a trace is stopped for a subscriber.")
_CiscoGgsnExtTraceStatusEntry_Object = MibTableRow
ciscoGgsnExtTraceStatusEntry = _CiscoGgsnExtTraceStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7, 1)
)
ciscoGgsnExtTraceStatusEntry.setIndexNames(
    (0, "CISCO-GGSN-EXT-MIB", "cGgsnExtTraceStatusImsi"),
)
if mibBuilder.loadTexts:
    ciscoGgsnExtTraceStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGgsnExtTraceStatusEntry.setDescription("Each entry in this table contains a set of trace parameters currently used by the subscriber along with his IMEI.")


class _CGgsnExtTraceStatusImsi_Type(SnmpAdminString):
    """Custom type cGgsnExtTraceStatusImsi based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 8),
    )


_CGgsnExtTraceStatusImsi_Type.__name__ = "SnmpAdminString"
_CGgsnExtTraceStatusImsi_Object = MibTableColumn
cGgsnExtTraceStatusImsi = _CGgsnExtTraceStatusImsi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7, 1, 1),
    _CGgsnExtTraceStatusImsi_Type()
)
cGgsnExtTraceStatusImsi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusImsi.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusImsi.setDescription("This object represents the IMSI of the subscriber who is being traced currently on this gateway.")


class _CGgsnExtTraceStatusImei_Type(SnmpAdminString):
    """Custom type cGgsnExtTraceStatusImei based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 8),
    )


_CGgsnExtTraceStatusImei_Type.__name__ = "SnmpAdminString"
_CGgsnExtTraceStatusImei_Object = MibTableColumn
cGgsnExtTraceStatusImei = _CGgsnExtTraceStatusImei_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7, 1, 2),
    _CGgsnExtTraceStatusImei_Type()
)
cGgsnExtTraceStatusImei.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusImei.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusImei.setDescription("This object represents the IMEI of the subscriber who is being traced currently on this gateway.")


class _CGgsnExtTraceStatusSource_Type(Integer32):
    """Custom type cGgsnExtTraceStatusSource based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("signaling", 1),
          ("management", 2))
    )


_CGgsnExtTraceStatusSource_Type.__name__ = "Integer32"
_CGgsnExtTraceStatusSource_Object = MibTableColumn
cGgsnExtTraceStatusSource = _CGgsnExtTraceStatusSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7, 1, 3),
    _CGgsnExtTraceStatusSource_Type()
)
cGgsnExtTraceStatusSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusSource.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusSource.setDescription("This object indicates the source through which an equipment trace has activated on the gateway for a subscriber. 'signaling' - tracing has been activated by gtp signaling messages. 'management' - tracing has been activated by the user directly on the gateway using a gateway management tool.")


class _CGgsnExtTraceStatusReference_Type(SnmpAdminString):
    """Custom type cGgsnExtTraceStatusReference based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CGgsnExtTraceStatusReference_Type.__name__ = "SnmpAdminString"
_CGgsnExtTraceStatusReference_Object = MibTableColumn
cGgsnExtTraceStatusReference = _CGgsnExtTraceStatusReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 3, 7, 1, 4),
    _CGgsnExtTraceStatusReference_Type()
)
cGgsnExtTraceStatusReference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusReference.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceStatusReference.setDescription("This object represents the trace reference of the subscriber who is being traced currently on this gateway.")
_CiscoGgsnExtNotifMgmt_ObjectIdentity = ObjectIdentity
ciscoGgsnExtNotifMgmt = _CiscoGgsnExtNotifMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 4)
)


class _CGgsnExtTraceNotifEnable_Type(TruthValue):
    """Custom type cGgsnExtTraceNotifEnable based on TruthValue"""
    defaultValue = 2


_CGgsnExtTraceNotifEnable_Type.__name__ = "TruthValue"
_CGgsnExtTraceNotifEnable_Object = MibScalar
cGgsnExtTraceNotifEnable = _CGgsnExtTraceNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 4, 1),
    _CGgsnExtTraceNotifEnable_Type()
)
cGgsnExtTraceNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cGgsnExtTraceNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtTraceNotifEnable.setDescription("This object represents whether cGgsnExtSubsTraceFailNotif is enabled or not. true - indicates that the notification is enabled. false - indicates that the notification is disabled.")
_CiscoGgsnExtNotifInfo_ObjectIdentity = ObjectIdentity
ciscoGgsnExtNotifInfo = _CiscoGgsnExtNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 5)
)
_CGgsnExtSubscriberMcc_Type = Unsigned32
_CGgsnExtSubscriberMcc_Object = MibScalar
cGgsnExtSubscriberMcc = _CGgsnExtSubscriberMcc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 5, 1),
    _CGgsnExtSubscriberMcc_Type()
)
cGgsnExtSubscriberMcc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMcc.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMcc.setDescription("MCC value of the subscriber, for which trace activation failure has occured.")
_CGgsnExtSubscriberMnc_Type = Unsigned32
_CGgsnExtSubscriberMnc_Object = MibScalar
cGgsnExtSubscriberMnc = _CGgsnExtSubscriberMnc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 5, 2),
    _CGgsnExtSubscriberMnc_Type()
)
cGgsnExtSubscriberMnc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMnc.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberMnc.setDescription("MNC value of the subscriber, for which trace activation failure has occured.")
_CGgsnExtSubscriberTraceId_Type = Unsigned32
_CGgsnExtSubscriberTraceId_Object = MibScalar
cGgsnExtSubscriberTraceId = _CGgsnExtSubscriberTraceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 5, 3),
    _CGgsnExtSubscriberTraceId_Type()
)
cGgsnExtSubscriberTraceId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceId.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscriberTraceId.setDescription("Trace Identifier of the subscriber, for which trace activation failure has occured.")
_CGgsnExtSubscrTraceFailReason_Type = DisplayString
_CGgsnExtSubscrTraceFailReason_Object = MibScalar
cGgsnExtSubscrTraceFailReason = _CGgsnExtSubscrTraceFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 1, 5, 4),
    _CGgsnExtSubscrTraceFailReason_Type()
)
cGgsnExtSubscrTraceFailReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cGgsnExtSubscrTraceFailReason.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtSubscrTraceFailReason.setDescription("Reason for the trace activation failure.")
_CiscoGgsnExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoGgsnExtMIBConform = _CiscoGgsnExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2)
)
_CGgsnExtMIBCompliances_ObjectIdentity = ObjectIdentity
cGgsnExtMIBCompliances = _CGgsnExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1)
)
_CGgsnExtMIBGroups_ObjectIdentity = ObjectIdentity
cGgsnExtMIBGroups = _CGgsnExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2)
)

# Managed Objects groups

cGgsnExtStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 1)
)
cGgsnExtStatisticsGroup.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtNoWaitSgsnLocalDelPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtNoReqSgsnLocalDelPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSentPdpUpdateReqs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtRcvdSuccPdpUpdateResponses"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtRcvdCoaMsgs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDiscardedCoaMsgs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSentCoaUpdateReqs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSentErrorIndications"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtRcvdErrorIndications"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTotalDtEnabled"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtRcvdDtPdpErrorIndications"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTotalDtUpdFailDeletedPDPs"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroup.setDescription("A collection of statistics objects in GGSN.")

cGgsnExtStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 2)
)
cGgsnExtStatusGroup.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtGtpPppRegenCreatedIntfs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtGtpDtActivePDPs"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnExtStatusGroup.setDescription("A collection of statistics objects in GGSN. This is deprecated by cGgsnExtStatusGroupRev1.")

cGgsnExtConfigurationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 3)
)
cGgsnExtConfigurationsGroup.setObjects(
    ("CISCO-GGSN-EXT-MIB", "cGgsnExtAaaAccountInterPeriod")
)
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroup.setDescription("A collection of configuration objects in GGSN. This is deprecated by cGgsnExtConfigurationsGroupRev1.")

cGgsnExtThruputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 4)
)
cGgsnExtThruputGroup.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputLastCollected"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtUpstreamByteCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDownstreamByteCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtUpstreamPktCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDownstreamPktCount"))
)
if mibBuilder.loadTexts:
    cGgsnExtThruputGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtThruputGroup.setDescription("A collection of throughput statistics objects in GGSN.")

cGgsnExtStatusGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 5)
)
cGgsnExtStatusGroupRev1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtGtpPppRegenCreatedIntfs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtGtpDtActivePDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtActivatedMs"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupRev1.setDescription("A collection of statistics objects in GGSN.")

cGgsnExtConfigurationsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 6)
)
cGgsnExtConfigurationsGroupRev1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtAaaAccountInterPeriod"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDfpCpuLoad"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDfpMemLoad"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputHistory"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtCallRateInterval"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtCallRateHistory"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtPrepaidStandAlone"))
)
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1.setDescription("A collection of configuration objects in GGSN.")

cGgsnExtStatisticsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 7)
)
cGgsnExtStatisticsGroupRev1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtPdpNonExistentMsgs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtCallRateLastCollected"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtCreatedPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtDeletedPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistCallRateInterval"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistCallRateLastCollected"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistCreatedPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistDeletedPDPs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistThruputLastCollected"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistUpstreamByteCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistDownstreamByteCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistUpstreamPktCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtHistDownstreamPktCount"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberTid"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMSAddrType"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMSAddr"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberSource"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberSGSNAddrType"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberSGSNAddr"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberAPN"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupRev1.setDescription("A collection of statistics objects in GGSN.")

cGgsnExtConfigurationsGroupRev1Sup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 8)
)
cGgsnExtConfigurationsGroupRev1Sup1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtRedundancyEnabled"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtChargSyncWindowSvcSeqnum"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtChargSyncWindowCdrSeqnum"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtChargSynWindowGtppSeqnum"))
)
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1Sup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1Sup1.setDescription("A collection of configuration objects in GGSN. This is supplementary to cGgsnExtConfigurationsGroupRev1.")

cGgsnExtStatisticsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 9)
)
cGgsnExtStatisticsGroupSup1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtTotalCreatedv4v6Pdps"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTotalDeletedv4v6Pdps"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup1.setDescription("A collection of objects for GgsnExtStatistics for dual stack support.This group is supplementary to cGgsnExtStatisticsGroupRev1.")

cGgsnExtStatusGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 10)
)
cGgsnExtStatusGroupSup1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtActivatedv4v6Gtpv0Pdp"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtActivatedv4v6Gtpv1Pdp"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtActivatedv4v6MobileStations"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupSup1.setDescription("A collection of objects related to IPv4v6 objects for GTP v0/v1 PDP Contexts and Mobile stations.This group is supplementary to cGgsnExtStatusGroupRev1.")

cGgsnExtStatisticsGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 11)
)
cGgsnExtStatisticsGroupSup2.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceActivatedSessions"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceSignalActivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceMgmtActivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceNewSesActivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceActSesActivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceSignalActivFailures"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceMgmtActivFailures"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceDeactivatedSessions"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceSignalDeactivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceMgmtDeactivations"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceSignalDeactivFailures"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceMgmtDeactivFailures"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceTotalXmlFiles"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceTotalXmlFailNotifFiles"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransSucc"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransPri"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransSec"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTotalTransFails"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransPriFails"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransRetries"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlFileTransSecFails"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup2.setDescription("A collection of objects for GgsnExtStatistics for subscriber trace support.This group is supplementary to cGgsnExtStatisticsGroupRev1.")

cGgsnExtConfigurationsGroupRev1Sup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 12)
)
cGgsnExtConfigurationsGroupRev1Sup2.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceBufferLimit"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceXmlTransferInterval"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceNotifEnable"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTracePrimaryUrl"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceSecondaryUrl"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceInfoTxFailRetry"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceInfoTxFailRetryInterval"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceRowStatus"))
)
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1Sup2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtConfigurationsGroupRev1Sup2.setDescription("A collection of configuration objects in this Gateway. This is supplementary to cGgsnExtConfigurationsGroupRev1.")

cGgsnExtStatusGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 13)
)
cGgsnExtStatusGroupSup2.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceStatusImei"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceStatusSource"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtTraceStatusReference"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatusGroupSup2.setDescription("A collection of objects related to subscriber tracing. This group is supplementary to cGgsnExtStatusGroupRev1.")

cGgsnExtNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 15)
)
cGgsnExtNotificationInfoGroup.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMcc"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMnc"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberTraceId"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscrTraceFailReason"))
)
if mibBuilder.loadTexts:
    cGgsnExtNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtNotificationInfoGroup.setDescription("A collection of objects to be used by the subscriber equipment trace activation failure notification.")

cGgsnExtStatisticsGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 16)
)
cGgsnExtStatisticsGroupSup3.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtConditionalIEMissingMsgs"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtInvalidReplyPeerMsgs"))
)
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    cGgsnExtStatisticsGroupSup3.setDescription("A collection of objects for GgsnExtStatistics for failure cause code counters.This group is supplementary to cGgsnExtStatisticsGroupRev1.")


# Notification objects

cGgsnExtSubsTraceFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 0, 1)
)
cGgsnExtSubsTraceFailNotif.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMcc"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberMnc"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscriberTraceId"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubscrTraceFailReason"))
)
if mibBuilder.loadTexts:
    cGgsnExtSubsTraceFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnExtSubsTraceFailNotif.setDescription("This notification is triggered on failure of a subscriber trace activation.")


# Notifications groups

cGgsnExtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 2, 14)
)
cGgsnExtNotificationsGroup.setObjects(
    ("CISCO-GGSN-EXT-MIB", "cGgsnExtSubsTraceFailNotif")
)
if mibBuilder.loadTexts:
    cGgsnExtNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnExtNotificationsGroup.setDescription("A notification group to support the subscriber equipment trace activation failure notification.")


# Agent capabilities


# Module compliance

cGgsnExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1, 1)
)
cGgsnExtMIBCompliance.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputGroup"))
)
if mibBuilder.loadTexts:
    cGgsnExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnExtMIBCompliance.setDescription("The compliance statements for entities which implement the CISCO-GGSN-EXT-MIB. This is deprecated by cGgsnExtMIBComplianceRev1.")

cGgsnExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1, 2)
)
cGgsnExtMIBComplianceRev1.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputGroup"))
)
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev1.setDescription("The compliance statements for entities which implement the CISCO-GGSN-EXT-MIB. This is deprecated by cGgsnExtMIBComplianceRev2.")

cGgsnExtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1, 3)
)
cGgsnExtMIBComplianceRev2.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1Sup1"))
)
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev2.setDescription("The compliance statements for entities which implement the CISCO-GGSN-EXT-MIB.This is deprecated by cGgsnExtMIBComplianceRev3.")

cGgsnExtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1, 4)
)
cGgsnExtMIBComplianceRev3.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1Sup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupSup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupSup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupRev1"))
)
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev3.setDescription("The compliance statements for entities which implement the CISCO-GGSN-EXT-MIB.")

cGgsnExtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 647, 2, 1, 5)
)
cGgsnExtMIBComplianceRev4.setObjects(
      *(("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtThruputGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1Sup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupSup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupSup1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupRev1"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatusGroupSup2"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtConfigurationsGroupRev1Sup2"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupSup2"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtNotificationsGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtNotificationInfoGroup"),
        ("CISCO-GGSN-EXT-MIB", "cGgsnExtStatisticsGroupSup3"))
)
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGgsnExtMIBComplianceRev4.setDescription("The compliance statements for entities which implement the CISCO-GGSN-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GGSN-EXT-MIB",
    **{"ciscoGgsnExtMIB": ciscoGgsnExtMIB,
       "ciscoGgsnExtMIBNotifs": ciscoGgsnExtMIBNotifs,
       "cGgsnExtSubsTraceFailNotif": cGgsnExtSubsTraceFailNotif,
       "ciscoGgsnExtMIBObjects": ciscoGgsnExtMIBObjects,
       "ciscoGgsnExtStatistics": ciscoGgsnExtStatistics,
       "cGgsnExtNoWaitSgsnLocalDelPDPs": cGgsnExtNoWaitSgsnLocalDelPDPs,
       "cGgsnExtNoReqSgsnLocalDelPDPs": cGgsnExtNoReqSgsnLocalDelPDPs,
       "cGgsnExtSentPdpUpdateReqs": cGgsnExtSentPdpUpdateReqs,
       "cGgsnExtRcvdSuccPdpUpdateResponses": cGgsnExtRcvdSuccPdpUpdateResponses,
       "cGgsnExtRcvdCoaMsgs": cGgsnExtRcvdCoaMsgs,
       "cGgsnExtDiscardedCoaMsgs": cGgsnExtDiscardedCoaMsgs,
       "cGgsnExtSentCoaUpdateReqs": cGgsnExtSentCoaUpdateReqs,
       "cGgsnExtSentErrorIndications": cGgsnExtSentErrorIndications,
       "cGgsnExtRcvdErrorIndications": cGgsnExtRcvdErrorIndications,
       "cGgsnExtTotalDtEnabled": cGgsnExtTotalDtEnabled,
       "cGgsnExtRcvdDtPdpErrorIndications": cGgsnExtRcvdDtPdpErrorIndications,
       "cGgsnExtTotalDtUpdFailDeletedPDPs": cGgsnExtTotalDtUpdFailDeletedPDPs,
       "cGgsnExtThruputStatsTable": cGgsnExtThruputStatsTable,
       "cGgsnExtThruputStatsEntry": cGgsnExtThruputStatsEntry,
       "cGgsnExtThruputInterval": cGgsnExtThruputInterval,
       "cGgsnExtThruputLastCollected": cGgsnExtThruputLastCollected,
       "cGgsnExtUpstreamByteCount": cGgsnExtUpstreamByteCount,
       "cGgsnExtDownstreamByteCount": cGgsnExtDownstreamByteCount,
       "cGgsnExtUpstreamPktCount": cGgsnExtUpstreamPktCount,
       "cGgsnExtDownstreamPktCount": cGgsnExtDownstreamPktCount,
       "cGgsnExtPdpNonExistentMsgs": cGgsnExtPdpNonExistentMsgs,
       "cGgsnExtCallRateStatsTable": cGgsnExtCallRateStatsTable,
       "cGgsnExtCallRateStatsEntry": cGgsnExtCallRateStatsEntry,
       "cGgsnExtCallRateStatsInterval": cGgsnExtCallRateStatsInterval,
       "cGgsnExtCallRateLastCollected": cGgsnExtCallRateLastCollected,
       "cGgsnExtCreatedPDPs": cGgsnExtCreatedPDPs,
       "cGgsnExtDeletedPDPs": cGgsnExtDeletedPDPs,
       "cGgsnExtHistCallRateStatsTable": cGgsnExtHistCallRateStatsTable,
       "cGgsnExtHistCallRateStatsEntry": cGgsnExtHistCallRateStatsEntry,
       "cGgsnExtHistCallRateIndex": cGgsnExtHistCallRateIndex,
       "cGgsnExtHistCallRateInterval": cGgsnExtHistCallRateInterval,
       "cGgsnExtHistCallRateLastCollected": cGgsnExtHistCallRateLastCollected,
       "cGgsnExtHistCreatedPDPs": cGgsnExtHistCreatedPDPs,
       "cGgsnExtHistDeletedPDPs": cGgsnExtHistDeletedPDPs,
       "cGgsnExtHistThruputStatsTable": cGgsnExtHistThruputStatsTable,
       "cGgsnExtHistThruputStatsEntry": cGgsnExtHistThruputStatsEntry,
       "cGgsnExtHistThruputIndex": cGgsnExtHistThruputIndex,
       "cGgsnExtHistThruputInterval": cGgsnExtHistThruputInterval,
       "cGgsnExtHistThruputLastCollected": cGgsnExtHistThruputLastCollected,
       "cGgsnExtHistUpstreamByteCount": cGgsnExtHistUpstreamByteCount,
       "cGgsnExtHistDownstreamByteCount": cGgsnExtHistDownstreamByteCount,
       "cGgsnExtHistUpstreamPktCount": cGgsnExtHistUpstreamPktCount,
       "cGgsnExtHistDownstreamPktCount": cGgsnExtHistDownstreamPktCount,
       "cGgsnExtSubscriberTable": cGgsnExtSubscriberTable,
       "cGgsnExtSubscriberEntry": cGgsnExtSubscriberEntry,
       "cGgsnExtSubscriberMsisdn": cGgsnExtSubscriberMsisdn,
       "cGgsnExtSubscriberTid": cGgsnExtSubscriberTid,
       "cGgsnExtSubscriberMSAddrType": cGgsnExtSubscriberMSAddrType,
       "cGgsnExtSubscriberMSAddr": cGgsnExtSubscriberMSAddr,
       "cGgsnExtSubscriberSource": cGgsnExtSubscriberSource,
       "cGgsnExtSubscriberSGSNAddrType": cGgsnExtSubscriberSGSNAddrType,
       "cGgsnExtSubscriberSGSNAddr": cGgsnExtSubscriberSGSNAddr,
       "cGgsnExtSubscriberAPN": cGgsnExtSubscriberAPN,
       "cGgsnExtTotalCreatedv4v6Pdps": cGgsnExtTotalCreatedv4v6Pdps,
       "cGgsnExtTotalDeletedv4v6Pdps": cGgsnExtTotalDeletedv4v6Pdps,
       "ciscoGgsnExtTraceStatistics": ciscoGgsnExtTraceStatistics,
       "cGgsnExtTraceActivatedSessions": cGgsnExtTraceActivatedSessions,
       "cGgsnExtTraceSignalActivations": cGgsnExtTraceSignalActivations,
       "cGgsnExtTraceMgmtActivations": cGgsnExtTraceMgmtActivations,
       "cGgsnExtTraceNewSesActivations": cGgsnExtTraceNewSesActivations,
       "cGgsnExtTraceActSesActivations": cGgsnExtTraceActSesActivations,
       "cGgsnExtTraceSignalActivFailures": cGgsnExtTraceSignalActivFailures,
       "cGgsnExtTraceMgmtActivFailures": cGgsnExtTraceMgmtActivFailures,
       "cGgsnExtTraceDeactivatedSessions": cGgsnExtTraceDeactivatedSessions,
       "cGgsnExtTraceSignalDeactivations": cGgsnExtTraceSignalDeactivations,
       "cGgsnExtTraceMgmtDeactivations": cGgsnExtTraceMgmtDeactivations,
       "cGgsnExtTraceSignalDeactivFailures": cGgsnExtTraceSignalDeactivFailures,
       "cGgsnExtTraceMgmtDeactivFailures": cGgsnExtTraceMgmtDeactivFailures,
       "ciscoGgsnExtTraceXmlStatistics": ciscoGgsnExtTraceXmlStatistics,
       "cGgsnExtTraceTotalXmlFiles": cGgsnExtTraceTotalXmlFiles,
       "cGgsnExtTraceTotalXmlFailNotifFiles": cGgsnExtTraceTotalXmlFailNotifFiles,
       "cGgsnExtTraceXmlFileTransSucc": cGgsnExtTraceXmlFileTransSucc,
       "cGgsnExtTraceXmlFileTransPri": cGgsnExtTraceXmlFileTransPri,
       "cGgsnExtTraceXmlFileTransSec": cGgsnExtTraceXmlFileTransSec,
       "cGgsnExtTraceXmlFileTotalTransFails": cGgsnExtTraceXmlFileTotalTransFails,
       "cGgsnExtTraceXmlFileTransPriFails": cGgsnExtTraceXmlFileTransPriFails,
       "cGgsnExtTraceXmlFileTransRetries": cGgsnExtTraceXmlFileTransRetries,
       "cGgsnExtTraceXmlFileTransSecFails": cGgsnExtTraceXmlFileTransSecFails,
       "cGgsnExtConditionalIEMissingMsgs": cGgsnExtConditionalIEMissingMsgs,
       "cGgsnExtInvalidReplyPeerMsgs": cGgsnExtInvalidReplyPeerMsgs,
       "ciscoGgsnExtConfigurations": ciscoGgsnExtConfigurations,
       "cGgsnExtAaaAccountInterPeriod": cGgsnExtAaaAccountInterPeriod,
       "cGgsnExtDfpCpuLoad": cGgsnExtDfpCpuLoad,
       "cGgsnExtDfpMemLoad": cGgsnExtDfpMemLoad,
       "cGgsnExtThruputHistory": cGgsnExtThruputHistory,
       "cGgsnExtCallRateInterval": cGgsnExtCallRateInterval,
       "cGgsnExtCallRateHistory": cGgsnExtCallRateHistory,
       "cGgsnExtPrepaidStandAlone": cGgsnExtPrepaidStandAlone,
       "cGgsnExtRedundancyEnabled": cGgsnExtRedundancyEnabled,
       "cGgsnExtChargSyncWindowSvcSeqnum": cGgsnExtChargSyncWindowSvcSeqnum,
       "cGgsnExtChargSyncWindowCdrSeqnum": cGgsnExtChargSyncWindowCdrSeqnum,
       "cGgsnExtChargSynWindowGtppSeqnum": cGgsnExtChargSynWindowGtppSeqnum,
       "cGgsnExtTraceBufferLimit": cGgsnExtTraceBufferLimit,
       "cGgsnExtTraceXmlTransferInterval": cGgsnExtTraceXmlTransferInterval,
       "cGgsnExtSubscriberTraceProfileTable": cGgsnExtSubscriberTraceProfileTable,
       "cGgsnExtSubscriberTraceProfileEntry": cGgsnExtSubscriberTraceProfileEntry,
       "cGgsnExtTraceProfile": cGgsnExtTraceProfile,
       "cGgsnExtTracePrimaryUrl": cGgsnExtTracePrimaryUrl,
       "cGgsnExtTraceSecondaryUrl": cGgsnExtTraceSecondaryUrl,
       "cGgsnExtTraceInfoTxFailRetry": cGgsnExtTraceInfoTxFailRetry,
       "cGgsnExtTraceInfoTxFailRetryInterval": cGgsnExtTraceInfoTxFailRetryInterval,
       "cGgsnExtTraceRowStatus": cGgsnExtTraceRowStatus,
       "ciscoGgsnExtStatus": ciscoGgsnExtStatus,
       "cGgsnExtGtpPppRegenCreatedIntfs": cGgsnExtGtpPppRegenCreatedIntfs,
       "cGgsnExtGtpDtActivePDPs": cGgsnExtGtpDtActivePDPs,
       "cGgsnExtActivatedMs": cGgsnExtActivatedMs,
       "cGgsnExtActivatedv4v6Gtpv0Pdp": cGgsnExtActivatedv4v6Gtpv0Pdp,
       "cGgsnExtActivatedv4v6Gtpv1Pdp": cGgsnExtActivatedv4v6Gtpv1Pdp,
       "cGgsnExtActivatedv4v6MobileStations": cGgsnExtActivatedv4v6MobileStations,
       "ciscoGgsnExtTraceStatusTable": ciscoGgsnExtTraceStatusTable,
       "ciscoGgsnExtTraceStatusEntry": ciscoGgsnExtTraceStatusEntry,
       "cGgsnExtTraceStatusImsi": cGgsnExtTraceStatusImsi,
       "cGgsnExtTraceStatusImei": cGgsnExtTraceStatusImei,
       "cGgsnExtTraceStatusSource": cGgsnExtTraceStatusSource,
       "cGgsnExtTraceStatusReference": cGgsnExtTraceStatusReference,
       "ciscoGgsnExtNotifMgmt": ciscoGgsnExtNotifMgmt,
       "cGgsnExtTraceNotifEnable": cGgsnExtTraceNotifEnable,
       "ciscoGgsnExtNotifInfo": ciscoGgsnExtNotifInfo,
       "cGgsnExtSubscriberMcc": cGgsnExtSubscriberMcc,
       "cGgsnExtSubscriberMnc": cGgsnExtSubscriberMnc,
       "cGgsnExtSubscriberTraceId": cGgsnExtSubscriberTraceId,
       "cGgsnExtSubscrTraceFailReason": cGgsnExtSubscrTraceFailReason,
       "ciscoGgsnExtMIBConform": ciscoGgsnExtMIBConform,
       "cGgsnExtMIBCompliances": cGgsnExtMIBCompliances,
       "cGgsnExtMIBCompliance": cGgsnExtMIBCompliance,
       "cGgsnExtMIBComplianceRev1": cGgsnExtMIBComplianceRev1,
       "cGgsnExtMIBComplianceRev2": cGgsnExtMIBComplianceRev2,
       "cGgsnExtMIBComplianceRev3": cGgsnExtMIBComplianceRev3,
       "cGgsnExtMIBComplianceRev4": cGgsnExtMIBComplianceRev4,
       "cGgsnExtMIBGroups": cGgsnExtMIBGroups,
       "cGgsnExtStatisticsGroup": cGgsnExtStatisticsGroup,
       "cGgsnExtStatusGroup": cGgsnExtStatusGroup,
       "cGgsnExtConfigurationsGroup": cGgsnExtConfigurationsGroup,
       "cGgsnExtThruputGroup": cGgsnExtThruputGroup,
       "cGgsnExtStatusGroupRev1": cGgsnExtStatusGroupRev1,
       "cGgsnExtConfigurationsGroupRev1": cGgsnExtConfigurationsGroupRev1,
       "cGgsnExtStatisticsGroupRev1": cGgsnExtStatisticsGroupRev1,
       "cGgsnExtConfigurationsGroupRev1Sup1": cGgsnExtConfigurationsGroupRev1Sup1,
       "cGgsnExtStatisticsGroupSup1": cGgsnExtStatisticsGroupSup1,
       "cGgsnExtStatusGroupSup1": cGgsnExtStatusGroupSup1,
       "cGgsnExtStatisticsGroupSup2": cGgsnExtStatisticsGroupSup2,
       "cGgsnExtConfigurationsGroupRev1Sup2": cGgsnExtConfigurationsGroupRev1Sup2,
       "cGgsnExtStatusGroupSup2": cGgsnExtStatusGroupSup2,
       "cGgsnExtNotificationsGroup": cGgsnExtNotificationsGroup,
       "cGgsnExtNotificationInfoGroup": cGgsnExtNotificationInfoGroup,
       "cGgsnExtStatisticsGroupSup3": cGgsnExtStatisticsGroupSup3}
)
