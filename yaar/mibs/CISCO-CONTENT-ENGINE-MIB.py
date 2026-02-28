# SNMP MIB module (CISCO-CONTENT-ENGINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTENT-ENGINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:51 2026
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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoContentEngineMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178)
)
if mibBuilder.loadTexts:
    ciscoContentEngineMIB.setRevisions(
        ("2004-04-21 00:00",
         "2004-02-10 00:00",
         "2002-05-20 00:00",
         "2000-02-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoContentEngineMIB.setLastUpdated("200404210000Z")
if mibBuilder.loadTexts:
    ciscoContentEngineMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoContentEngineMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-webcache@cisco.com")
if mibBuilder.loadTexts:
    ciscoContentEngineMIB.setDescription("The MIB module for the Cisco Content Engine from Cisco Systems, Inc.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AlarmSeverity(TextualConvention, Integer32):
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
        *(("critical", 1),
          ("major", 2),
          ("minor", 3))
    )

    if mibBuilder.loadTexts:
        description = "Each alarm type defined by a vendor type employed by the system has an associated severity. Bellcore TR-NWT-000474 defines these severities as follows: 'critical' An alarm used to indicate a severe, service- affecting condition has occurred and that immediate corrective action is imperative, regardless of the time of day or day of the week. 'major' An alarm used for hardware or software conditions that indicate a serious disruption of service or the malfunctioning or failure of important hardware. These troubles require the immediate attention and response of a technician to restore or maintain system capability. The urgency is less than in critical situations because of a lesser immediate or impending effect on service or system performance. 'minor' An alarm used for troubles that do not have a serious effect on service to customers or for troubles in hardware that are not essential to the operation of the system."


# MIB Managed Objects in the order of their OIDs

_CiscoContentEngineMIBObjects_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBObjects = _CiscoContentEngineMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1)
)
_CceHttpGroup_ObjectIdentity = ObjectIdentity
cceHttpGroup = _CceHttpGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1)
)
_CceHttpRequests_ObjectIdentity = ObjectIdentity
cceHttpRequests = _CceHttpRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1)
)
_CceHttpRequestsTotal_Type = Counter32
_CceHttpRequestsTotal_Object = MibScalar
cceHttpRequestsTotal = _CceHttpRequestsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 1),
    _CceHttpRequestsTotal_Type()
)
cceHttpRequestsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsTotal.setDescription("Total number of end-user requests the HTTP proxy has received.")
_CceHttpRequestsNoCacheTotal_Type = Counter32
_CceHttpRequestsNoCacheTotal_Object = MibScalar
cceHttpRequestsNoCacheTotal = _CceHttpRequestsNoCacheTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 2),
    _CceHttpRequestsNoCacheTotal_Type()
)
cceHttpRequestsNoCacheTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsNoCacheTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsNoCacheTotal.setDescription("Total number of end-user requests the HTTP proxy has received which contain a header directive indicating that the object cannot be cached.")
_CceHttpRequestsClientErrorTotal_Type = Counter32
_CceHttpRequestsClientErrorTotal_Object = MibScalar
cceHttpRequestsClientErrorTotal = _CceHttpRequestsClientErrorTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 3),
    _CceHttpRequestsClientErrorTotal_Type()
)
cceHttpRequestsClientErrorTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsClientErrorTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsClientErrorTotal.setDescription("Total number of times the HTTP proxy has failed to fulfill a request due to errors caused by client connections.")
_CceHttpRequestsServerErrorTotal_Type = Counter32
_CceHttpRequestsServerErrorTotal_Object = MibScalar
cceHttpRequestsServerErrorTotal = _CceHttpRequestsServerErrorTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 4),
    _CceHttpRequestsServerErrorTotal_Type()
)
cceHttpRequestsServerErrorTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsServerErrorTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsServerErrorTotal.setDescription("Total number of times the HTTP proxy has failed to fulfill a request due to errors while fetching objects not in cache from remote servers.")
_CceHttpRequestsBlocked_Type = Counter32
_CceHttpRequestsBlocked_Object = MibScalar
cceHttpRequestsBlocked = _CceHttpRequestsBlocked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 5),
    _CceHttpRequestsBlocked_Type()
)
cceHttpRequestsBlocked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBlocked.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBlocked.setDescription("The number of times the HTTP proxy has blocked a request due to URL filtering or rules template blocking.")
_CceHttpRequestsHits_Type = Counter32
_CceHttpRequestsHits_Object = MibScalar
cceHttpRequestsHits = _CceHttpRequestsHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 6),
    _CceHttpRequestsHits_Type()
)
cceHttpRequestsHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsHits.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsHits.setDescription("Total number of end-user requests whose response body was retrieved from the populated cache of the HTTP proxy.")
_CceHttpRequestsMisses_Type = Counter32
_CceHttpRequestsMisses_Object = MibScalar
cceHttpRequestsMisses = _CceHttpRequestsMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 7),
    _CceHttpRequestsMisses_Type()
)
cceHttpRequestsMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsMisses.setDescription("Total number of end-user requests whose response body is retrieved from remote servers.")
_CceHttpRequestsBytesServedHits_Type = Counter32
_CceHttpRequestsBytesServedHits_Object = MibScalar
cceHttpRequestsBytesServedHits = _CceHttpRequestsBytesServedHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 8),
    _CceHttpRequestsBytesServedHits_Type()
)
cceHttpRequestsBytesServedHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServedHits.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServedHits.setDescription("Total number of bytes in the response bodies the HTTP proxy retrieved directly from its populated cache.")
_CceHttpRequestsBytesServedMisses_Type = Counter32
_CceHttpRequestsBytesServedMisses_Object = MibScalar
cceHttpRequestsBytesServedMisses = _CceHttpRequestsBytesServedMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 9),
    _CceHttpRequestsBytesServedMisses_Type()
)
cceHttpRequestsBytesServedMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServedMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServedMisses.setDescription("Total number of bytes in the response bodies the HTTP proxy retrieved from remote servers.")
_CceHttpRequestsImsInmTotalCache_Type = Counter32
_CceHttpRequestsImsInmTotalCache_Object = MibScalar
cceHttpRequestsImsInmTotalCache = _CceHttpRequestsImsInmTotalCache_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 10),
    _CceHttpRequestsImsInmTotalCache_Type()
)
cceHttpRequestsImsInmTotalCache.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsImsInmTotalCache.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsImsInmTotalCache.setDescription("Total number of If-Modified-Since (IMS) and If-Not-Matched (INM) requests from the client served from the populated cache of the HTTP proxy without revalidation.")
_CceHttpRequestsImsInmTotalReval_Type = Counter32
_CceHttpRequestsImsInmTotalReval_Object = MibScalar
cceHttpRequestsImsInmTotalReval = _CceHttpRequestsImsInmTotalReval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 11),
    _CceHttpRequestsImsInmTotalReval_Type()
)
cceHttpRequestsImsInmTotalReval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsImsInmTotalReval.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsImsInmTotalReval.setDescription("Total number of If-Modified-Since (IMS) and If-Not-Matched (INM) requests from the client served from the populated cache of the HTTP proxy and revalidated with an IMS to the server.")
_CceHttpRequestsBytesClientIn_Type = Counter32
_CceHttpRequestsBytesClientIn_Object = MibScalar
cceHttpRequestsBytesClientIn = _CceHttpRequestsBytesClientIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 12),
    _CceHttpRequestsBytesClientIn_Type()
)
cceHttpRequestsBytesClientIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesClientIn.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesClientIn.setDescription("Total number of bytes received by the HTTP proxy from clients.")
_CceHttpRequestsBytesClientOut_Type = Counter32
_CceHttpRequestsBytesClientOut_Object = MibScalar
cceHttpRequestsBytesClientOut = _CceHttpRequestsBytesClientOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 13),
    _CceHttpRequestsBytesClientOut_Type()
)
cceHttpRequestsBytesClientOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesClientOut.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesClientOut.setDescription("Total number of bytes delivered by the HTTP proxy to clients.")
_CceHttpRequestsBytesServerIn_Type = Counter32
_CceHttpRequestsBytesServerIn_Object = MibScalar
cceHttpRequestsBytesServerIn = _CceHttpRequestsBytesServerIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 14),
    _CceHttpRequestsBytesServerIn_Type()
)
cceHttpRequestsBytesServerIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServerIn.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServerIn.setDescription("Total number of bytes received by the HTTP proxy from remote servers.")
_CceHttpRequestsBytesServerOut_Type = Counter32
_CceHttpRequestsBytesServerOut_Object = MibScalar
cceHttpRequestsBytesServerOut = _CceHttpRequestsBytesServerOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 15),
    _CceHttpRequestsBytesServerOut_Type()
)
cceHttpRequestsBytesServerOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServerOut.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpRequestsBytesServerOut.setDescription("Total number of bytes transmitted by the HTTP proxy to remote servers.")
_CceHttpHCRequestsTotal_Type = Counter64
_CceHttpHCRequestsTotal_Object = MibScalar
cceHttpHCRequestsTotal = _CceHttpHCRequestsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 16),
    _CceHttpHCRequestsTotal_Type()
)
cceHttpHCRequestsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsTotal.setDescription("Total number of end-user requests the HTTP proxy has received. This object is a 64-bit version of cceHttpRequestsTotal.")
_CceHttpHCRequestsNoCacheTotal_Type = Counter64
_CceHttpHCRequestsNoCacheTotal_Object = MibScalar
cceHttpHCRequestsNoCacheTotal = _CceHttpHCRequestsNoCacheTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 17),
    _CceHttpHCRequestsNoCacheTotal_Type()
)
cceHttpHCRequestsNoCacheTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsNoCacheTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsNoCacheTotal.setDescription("Total number of end-user requests the HTTP proxy has received which contain a header directive indicating that the object cannot be cached. This object is a 64-bit version of cceHttpRequestsNoCacheTotal.")
_CceHttpHCRequestsClientErrorTotal_Type = Counter64
_CceHttpHCRequestsClientErrorTotal_Object = MibScalar
cceHttpHCRequestsClientErrorTotal = _CceHttpHCRequestsClientErrorTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 18),
    _CceHttpHCRequestsClientErrorTotal_Type()
)
cceHttpHCRequestsClientErrorTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsClientErrorTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsClientErrorTotal.setDescription("Total number of times the HTTP proxy has failed to fulfill a request due to errors caused by client connections. This object is a 64-bit version of cceHttpRequestsClientErrorTotal.")
_CceHttpHCRequestsServerErrorTotal_Type = Counter64
_CceHttpHCRequestsServerErrorTotal_Object = MibScalar
cceHttpHCRequestsServerErrorTotal = _CceHttpHCRequestsServerErrorTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 19),
    _CceHttpHCRequestsServerErrorTotal_Type()
)
cceHttpHCRequestsServerErrorTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsServerErrorTotal.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsServerErrorTotal.setDescription("Total number of times the HTTP proxy has failed to fulfill a request due to errors while fetching objects not in cache from remote servers. This object is a 64-bit version of cceHttpRequestsServerErrorTotal.")
_CceHttpHCRequestsBlocked_Type = Counter64
_CceHttpHCRequestsBlocked_Object = MibScalar
cceHttpHCRequestsBlocked = _CceHttpHCRequestsBlocked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 20),
    _CceHttpHCRequestsBlocked_Type()
)
cceHttpHCRequestsBlocked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBlocked.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBlocked.setDescription("The number of times the HTTP proxy has blocked a request due to URL filtering or rules template blocking. This object is a 64-bit version of cceHttpRequestsBlocked.")
_CceHttpHCRequestsHits_Type = Counter64
_CceHttpHCRequestsHits_Object = MibScalar
cceHttpHCRequestsHits = _CceHttpHCRequestsHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 21),
    _CceHttpHCRequestsHits_Type()
)
cceHttpHCRequestsHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsHits.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsHits.setDescription("Total number of end-user requests whose response body was retrieved from the populated cache of the HTTP proxy. This object is a 64-bit version of cceHttpRequestsHits.")
_CceHttpHCRequestsMisses_Type = Counter64
_CceHttpHCRequestsMisses_Object = MibScalar
cceHttpHCRequestsMisses = _CceHttpHCRequestsMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 22),
    _CceHttpHCRequestsMisses_Type()
)
cceHttpHCRequestsMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsMisses.setDescription("Total number of end-user requests whose response body is retrieved from remote servers. This object is a 64-bit version of cceHttpRequestsMisses.")
_CceHttpHCRequestsBytesServedHits_Type = Counter64
_CceHttpHCRequestsBytesServedHits_Object = MibScalar
cceHttpHCRequestsBytesServedHits = _CceHttpHCRequestsBytesServedHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 23),
    _CceHttpHCRequestsBytesServedHits_Type()
)
cceHttpHCRequestsBytesServedHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServedHits.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServedHits.setDescription("Total number of bytes in the response bodies the HTTP proxy retrieved directly from its populated cache. This object is a 64-bit version of cceHttpRequestsBytesServedHits.")
_CceHttpHCRequestsBytesServedMisses_Type = Counter64
_CceHttpHCRequestsBytesServedMisses_Object = MibScalar
cceHttpHCRequestsBytesServedMisses = _CceHttpHCRequestsBytesServedMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 24),
    _CceHttpHCRequestsBytesServedMisses_Type()
)
cceHttpHCRequestsBytesServedMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServedMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServedMisses.setDescription("Total number of bytes in the response bodies the HTTP proxy retrieved from remote servers. This object is a 64-bit version of cceHttpRequestsBytesServedMisses.")
_CceHttpHCRequestsImsInmTotalCache_Type = Counter64
_CceHttpHCRequestsImsInmTotalCache_Object = MibScalar
cceHttpHCRequestsImsInmTotalCache = _CceHttpHCRequestsImsInmTotalCache_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 25),
    _CceHttpHCRequestsImsInmTotalCache_Type()
)
cceHttpHCRequestsImsInmTotalCache.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsImsInmTotalCache.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsImsInmTotalCache.setDescription("Total number of If-Modified-Since (IMS) and If-Not-Matched (INM) requests from the client served from the populated cache of the HTTP proxy without revalidation. This object is a 64-bit version of cceHttpRequestsImsInmTotalCache.")
_CceHttpHCRequestsImsInmTotalReval_Type = Counter64
_CceHttpHCRequestsImsInmTotalReval_Object = MibScalar
cceHttpHCRequestsImsInmTotalReval = _CceHttpHCRequestsImsInmTotalReval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 26),
    _CceHttpHCRequestsImsInmTotalReval_Type()
)
cceHttpHCRequestsImsInmTotalReval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsImsInmTotalReval.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsImsInmTotalReval.setDescription("Total number of If-Modified-Since (IMS) and If-Not-Matched (INM) requests from the client served from the populated cache of the HTTP proxy and revalidated with an IMS to the server. This object is a 64-bit version of cceHttpRequestsImsInmTotalReval.")
_CceHttpHCRequestsBytesClientIn_Type = Counter64
_CceHttpHCRequestsBytesClientIn_Object = MibScalar
cceHttpHCRequestsBytesClientIn = _CceHttpHCRequestsBytesClientIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 27),
    _CceHttpHCRequestsBytesClientIn_Type()
)
cceHttpHCRequestsBytesClientIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesClientIn.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesClientIn.setDescription("Total number of bytes received by the HTTP proxy from clients. This object is a 64-bit version of cceHttpRequestsBytesClientIn.")
_CceHttpHCRequestsBytesClientOut_Type = Counter64
_CceHttpHCRequestsBytesClientOut_Object = MibScalar
cceHttpHCRequestsBytesClientOut = _CceHttpHCRequestsBytesClientOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 28),
    _CceHttpHCRequestsBytesClientOut_Type()
)
cceHttpHCRequestsBytesClientOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesClientOut.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesClientOut.setDescription("Total number of bytes delivered by the HTTP proxy to clients. This object is a 64-bit version of cceHttpRequestsBytesClientOut.")
_CceHttpHCRequestsBytesServerIn_Type = Counter64
_CceHttpHCRequestsBytesServerIn_Object = MibScalar
cceHttpHCRequestsBytesServerIn = _CceHttpHCRequestsBytesServerIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 29),
    _CceHttpHCRequestsBytesServerIn_Type()
)
cceHttpHCRequestsBytesServerIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServerIn.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServerIn.setDescription("Total number of bytes received by the HTTP proxy from remote servers. This object is a 64-bit version of cceHttpRequestsBytesServerIn.")
_CceHttpHCRequestsBytesServerOut_Type = Counter64
_CceHttpHCRequestsBytesServerOut_Object = MibScalar
cceHttpHCRequestsBytesServerOut = _CceHttpHCRequestsBytesServerOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 1, 30),
    _CceHttpHCRequestsBytesServerOut_Type()
)
cceHttpHCRequestsBytesServerOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServerOut.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCRequestsBytesServerOut.setDescription("Total number of bytes transmitted by the HTTP proxy to remote servers. This object is a 64-bit version of cceHttpRequestsBytesServerOut.")
_CceHttpPerf_ObjectIdentity = ObjectIdentity
cceHttpPerf = _CceHttpPerf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2)
)


class _CceHttpPerfSamplingTime_Type(Unsigned32):
    """Custom type cceHttpPerfSamplingTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfSamplingTime_Type.__name__ = "Unsigned32"
_CceHttpPerfSamplingTime_Object = MibScalar
cceHttpPerfSamplingTime = _CceHttpPerfSamplingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 1),
    _CceHttpPerfSamplingTime_Type()
)
cceHttpPerfSamplingTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfSamplingTime.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfSamplingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cceHttpPerfSamplingTime.setDescription("Number of seconds in the last sampling time interval used to calculate the value of the cceHttpPerfReqPerSec and cceHttpPerfBytesPerSec objects.")


class _CceHttpPerfReqPerSec_Type(Unsigned32):
    """Custom type cceHttpPerfReqPerSec based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfReqPerSec_Type.__name__ = "Unsigned32"
_CceHttpPerfReqPerSec_Object = MibScalar
cceHttpPerfReqPerSec = _CceHttpPerfReqPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 2),
    _CceHttpPerfReqPerSec_Type()
)
cceHttpPerfReqPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfReqPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfReqPerSec.setDescription("Number of requests per second the HTTP proxy has been servicing in the last sampling time.")


class _CceHttpPerfBytesPerSec_Type(Unsigned32):
    """Custom type cceHttpPerfBytesPerSec based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfBytesPerSec_Type.__name__ = "Unsigned32"
_CceHttpPerfBytesPerSec_Object = MibScalar
cceHttpPerfBytesPerSec = _CceHttpPerfBytesPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 3),
    _CceHttpPerfBytesPerSec_Type()
)
cceHttpPerfBytesPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfBytesPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfBytesPerSec.setUnits("bytes-per-second")
if mibBuilder.loadTexts:
    cceHttpPerfBytesPerSec.setDescription("Bytes per second served in the last sampling time.")


class _CceHttpPerfServiceTime_Type(Unsigned32):
    """Custom type cceHttpPerfServiceTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfServiceTime_Type.__name__ = "Unsigned32"
_CceHttpPerfServiceTime_Object = MibScalar
cceHttpPerfServiceTime = _CceHttpPerfServiceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 4),
    _CceHttpPerfServiceTime_Type()
)
cceHttpPerfServiceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfServiceTime.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfServiceTime.setUnits("milliseconds-per-req")
if mibBuilder.loadTexts:
    cceHttpPerfServiceTime.setDescription("Average duration of each connection serviced by the HTTP proxy.")


class _CceHttpPerfHitServiceTime_Type(Unsigned32):
    """Custom type cceHttpPerfHitServiceTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfHitServiceTime_Type.__name__ = "Unsigned32"
_CceHttpPerfHitServiceTime_Object = MibScalar
cceHttpPerfHitServiceTime = _CceHttpPerfHitServiceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 5),
    _CceHttpPerfHitServiceTime_Type()
)
cceHttpPerfHitServiceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfHitServiceTime.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfHitServiceTime.setUnits("milliseconds-per-req")
if mibBuilder.loadTexts:
    cceHttpPerfHitServiceTime.setDescription("Average duration required for the HTTP proxy to send a hit response. A hit response is a response for which the object can be serviced from the populated cache of the HTTP proxy.")


class _CceHttpPerfMissServiceTime_Type(Unsigned32):
    """Custom type cceHttpPerfMissServiceTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfMissServiceTime_Type.__name__ = "Unsigned32"
_CceHttpPerfMissServiceTime_Object = MibScalar
cceHttpPerfMissServiceTime = _CceHttpPerfMissServiceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 6),
    _CceHttpPerfMissServiceTime_Type()
)
cceHttpPerfMissServiceTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfMissServiceTime.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfMissServiceTime.setUnits("milliseconds-per-req")
if mibBuilder.loadTexts:
    cceHttpPerfMissServiceTime.setDescription("Average duration required for the HTTP proxy to send a miss response. A miss response is a response for which the object cannot be serviced from the populated cache of the HTTP proxy.")


class _CceHttpPerfObjectSize_Type(Unsigned32):
    """Custom type cceHttpPerfObjectSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CceHttpPerfObjectSize_Type.__name__ = "Unsigned32"
_CceHttpPerfObjectSize_Object = MibScalar
cceHttpPerfObjectSize = _CceHttpPerfObjectSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 7),
    _CceHttpPerfObjectSize_Type()
)
cceHttpPerfObjectSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfObjectSize.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfObjectSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cceHttpPerfObjectSize.setDescription("Average size of the object served from the HTTP proxy.")


class _CceHttpPerfCpuLoad_Type(Unsigned32):
    """Custom type cceHttpPerfCpuLoad based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CceHttpPerfCpuLoad_Type.__name__ = "Unsigned32"
_CceHttpPerfCpuLoad_Object = MibScalar
cceHttpPerfCpuLoad = _CceHttpPerfCpuLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 1, 2, 8),
    _CceHttpPerfCpuLoad_Type()
)
cceHttpPerfCpuLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceHttpPerfCpuLoad.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfCpuLoad.setUnits("percentage")
if mibBuilder.loadTexts:
    cceHttpPerfCpuLoad.setDescription("Percentage of CPU load for the last 4 second sampling time interval.")
_CceWmtGroup_ObjectIdentity = ObjectIdentity
cceWmtGroup = _CceWmtGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2)
)
_CceWmtRequests_ObjectIdentity = ObjectIdentity
cceWmtRequests = _CceWmtRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1)
)
_CceWmtTotalRequests_Type = Counter32
_CceWmtTotalRequests_Object = MibScalar
cceWmtTotalRequests = _CceWmtTotalRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 1),
    _CceWmtTotalRequests_Type()
)
cceWmtTotalRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalRequests.setDescription("Total number of end-user requests the WMT proxy/server has received.")
_CceWmtTotalClientErrors_Type = Counter32
_CceWmtTotalClientErrors_Object = MibScalar
cceWmtTotalClientErrors = _CceWmtTotalClientErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 2),
    _CceWmtTotalClientErrors_Type()
)
cceWmtTotalClientErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalClientErrors.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalClientErrors.setDescription("Total number of times the WMT proxy/server has failed to fulfill a request due to errors caused by client connections.")
_CceWmtTotalServerErrors_Type = Counter32
_CceWmtTotalServerErrors_Object = MibScalar
cceWmtTotalServerErrors = _CceWmtTotalServerErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 3),
    _CceWmtTotalServerErrors_Type()
)
cceWmtTotalServerErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalServerErrors.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalServerErrors.setDescription("Total number of times the WMT proxy has failed to fulfill a request due to errors while fetching objects not in cache from remote servers.")
_CceWmtBlockedRequests_Type = Counter32
_CceWmtBlockedRequests_Object = MibScalar
cceWmtBlockedRequests = _CceWmtBlockedRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 4),
    _CceWmtBlockedRequests_Type()
)
cceWmtBlockedRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtBlockedRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtBlockedRequests.setDescription("The number of times the WMT proxy/server has blocked a request due to URL filtering or rules template blocking.")
_CceWmtRequestHits_Type = Counter32
_CceWmtRequestHits_Object = MibScalar
cceWmtRequestHits = _CceWmtRequestHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 5),
    _CceWmtRequestHits_Type()
)
cceWmtRequestHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtRequestHits.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtRequestHits.setDescription("Total number of end-user requests whose response body was retrieved from the populated cache of the WMT proxy.")
_CceWmtRequestMisses_Type = Counter32
_CceWmtRequestMisses_Object = MibScalar
cceWmtRequestMisses = _CceWmtRequestMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 6),
    _CceWmtRequestMisses_Type()
)
cceWmtRequestMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtRequestMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtRequestMisses.setDescription("Total number of end-user requests whose response body is retrieved from remote servers.")
_CceWmtRequestHitsBytesServed_Type = Counter32
_CceWmtRequestHitsBytesServed_Object = MibScalar
cceWmtRequestHitsBytesServed = _CceWmtRequestHitsBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 7),
    _CceWmtRequestHitsBytesServed_Type()
)
cceWmtRequestHitsBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtRequestHitsBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtRequestHitsBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtRequestHitsBytesServed.setDescription("Total number of bytes in the response bodies the WMT proxy retrieved directly from its populated cache.")
_CceWmtRequestMissesBytesServed_Type = Counter32
_CceWmtRequestMissesBytesServed_Object = MibScalar
cceWmtRequestMissesBytesServed = _CceWmtRequestMissesBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 8),
    _CceWmtRequestMissesBytesServed_Type()
)
cceWmtRequestMissesBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtRequestMissesBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtRequestMissesBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtRequestMissesBytesServed.setDescription("Total number of bytes in the response bodies the WMT proxy retrieved from remote servers.")
_CceWmtTotalLiveRequests_Type = Counter32
_CceWmtTotalLiveRequests_Object = MibScalar
cceWmtTotalLiveRequests = _CceWmtTotalLiveRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 9),
    _CceWmtTotalLiveRequests_Type()
)
cceWmtTotalLiveRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalLiveRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalLiveRequests.setDescription("Total number of end-user live requests the WMT proxy/server has received.")
_CceWmtLiveRequestBytes_Type = Counter32
_CceWmtLiveRequestBytes_Object = MibScalar
cceWmtLiveRequestBytes = _CceWmtLiveRequestBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 10),
    _CceWmtLiveRequestBytes_Type()
)
cceWmtLiveRequestBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtLiveRequestBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtLiveRequestBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtLiveRequestBytes.setDescription("Total number of live splitting bytes served from the WMT proxy/server.")
_CceWmtTotalMmsuRequests_Type = Counter32
_CceWmtTotalMmsuRequests_Object = MibScalar
cceWmtTotalMmsuRequests = _CceWmtTotalMmsuRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 11),
    _CceWmtTotalMmsuRequests_Type()
)
cceWmtTotalMmsuRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalMmsuRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalMmsuRequests.setDescription("Total number of end-user MMSU (Microsoft Media Service over UDP) requests the WMT proxy/server has received.")
_CceWmtTotalMmsuBytes_Type = Counter32
_CceWmtTotalMmsuBytes_Object = MibScalar
cceWmtTotalMmsuBytes = _CceWmtTotalMmsuBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 12),
    _CceWmtTotalMmsuBytes_Type()
)
cceWmtTotalMmsuBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalMmsuBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalMmsuBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalMmsuBytes.setDescription("Total number of bytes served through MMSU from WMT proxy/server.")
_CceWmtTotalMmstRequests_Type = Counter32
_CceWmtTotalMmstRequests_Object = MibScalar
cceWmtTotalMmstRequests = _CceWmtTotalMmstRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 13),
    _CceWmtTotalMmstRequests_Type()
)
cceWmtTotalMmstRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalMmstRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalMmstRequests.setDescription("Total number of end-user MMST (Microsoft Media Service over TCP) requests the WMT proxy/server has received.")
_CceWmtTotalMmstBytes_Type = Counter32
_CceWmtTotalMmstBytes_Object = MibScalar
cceWmtTotalMmstBytes = _CceWmtTotalMmstBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 14),
    _CceWmtTotalMmstBytes_Type()
)
cceWmtTotalMmstBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalMmstBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalMmstBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalMmstBytes.setDescription("Total number of bytes served through MMST from WMT proxy/server.")
_CceWmtTotalHttpRequests_Type = Counter32
_CceWmtTotalHttpRequests_Object = MibScalar
cceWmtTotalHttpRequests = _CceWmtTotalHttpRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 15),
    _CceWmtTotalHttpRequests_Type()
)
cceWmtTotalHttpRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalHttpRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalHttpRequests.setDescription("Total number of end-user HTTP requests the WMT proxy/server has received.")
_CceWmtTotalHttpBytes_Type = Counter32
_CceWmtTotalHttpBytes_Object = MibScalar
cceWmtTotalHttpBytes = _CceWmtTotalHttpBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 16),
    _CceWmtTotalHttpBytes_Type()
)
cceWmtTotalHttpBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalHttpBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalHttpBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalHttpBytes.setDescription("Total number of bytes served through HTTP from WMT proxy/server.")
_CceWmtTotalMulticastBytes_Type = Counter32
_CceWmtTotalMulticastBytes_Object = MibScalar
cceWmtTotalMulticastBytes = _CceWmtTotalMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 17),
    _CceWmtTotalMulticastBytes_Type()
)
cceWmtTotalMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalMulticastBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalMulticastBytes.setDescription("Total number of bytes served through multicast from WMT server.")
_CceWmtTotalRtspuRequests_Type = Counter32
_CceWmtTotalRtspuRequests_Object = MibScalar
cceWmtTotalRtspuRequests = _CceWmtTotalRtspuRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 18),
    _CceWmtTotalRtspuRequests_Type()
)
cceWmtTotalRtspuRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalRtspuRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalRtspuRequests.setDescription("Total number of end-user RTSPU (Microsoft Media Service over UDP) requests the WMT proxy/server has received.")
_CceWmtTotalRtspuBytes_Type = Counter32
_CceWmtTotalRtspuBytes_Object = MibScalar
cceWmtTotalRtspuBytes = _CceWmtTotalRtspuBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 19),
    _CceWmtTotalRtspuBytes_Type()
)
cceWmtTotalRtspuBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalRtspuBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalRtspuBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalRtspuBytes.setDescription("Total number of bytes served through RTSPU from WMT proxy/server.")
_CceWmtTotalRtsptRequests_Type = Counter32
_CceWmtTotalRtsptRequests_Object = MibScalar
cceWmtTotalRtsptRequests = _CceWmtTotalRtsptRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 20),
    _CceWmtTotalRtsptRequests_Type()
)
cceWmtTotalRtsptRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalRtsptRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalRtsptRequests.setDescription("Total number of end-user RTSPT (Microsoft Media Service over TCP) requests the WMT proxy/server has received.")
_CceWmtTotalRtsptBytes_Type = Counter32
_CceWmtTotalRtsptBytes_Object = MibScalar
cceWmtTotalRtsptBytes = _CceWmtTotalRtsptBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 1, 21),
    _CceWmtTotalRtsptBytes_Type()
)
cceWmtTotalRtsptBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtTotalRtsptBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtTotalRtsptBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtTotalRtsptBytes.setDescription("Total number of bytes served through RTSPT from WMT proxy/server.")
_CceWmtHCRequests_ObjectIdentity = ObjectIdentity
cceWmtHCRequests = _CceWmtHCRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2)
)
_CceWmtHCRequestHitsBytesServed_Type = Counter64
_CceWmtHCRequestHitsBytesServed_Object = MibScalar
cceWmtHCRequestHitsBytesServed = _CceWmtHCRequestHitsBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 1),
    _CceWmtHCRequestHitsBytesServed_Type()
)
cceWmtHCRequestHitsBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCRequestHitsBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCRequestHitsBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCRequestHitsBytesServed.setDescription("Total number of bytes in the response bodies the WMT proxy retrieved directly from its populated cache.")
_CceWmtHCRequestMissesBytesServed_Type = Counter64
_CceWmtHCRequestMissesBytesServed_Object = MibScalar
cceWmtHCRequestMissesBytesServed = _CceWmtHCRequestMissesBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 2),
    _CceWmtHCRequestMissesBytesServed_Type()
)
cceWmtHCRequestMissesBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCRequestMissesBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCRequestMissesBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCRequestMissesBytesServed.setDescription("Total number of bytes in the response bodies the WMT proxy retrieved from remote servers.")
_CceWmtHCLiveRequestBytes_Type = Counter64
_CceWmtHCLiveRequestBytes_Object = MibScalar
cceWmtHCLiveRequestBytes = _CceWmtHCLiveRequestBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 3),
    _CceWmtHCLiveRequestBytes_Type()
)
cceWmtHCLiveRequestBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCLiveRequestBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCLiveRequestBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCLiveRequestBytes.setDescription("Total number of live splitting bytes served from the WMT proxy/server.")
_CceWmtHCTotalMmsuBytes_Type = Counter64
_CceWmtHCTotalMmsuBytes_Object = MibScalar
cceWmtHCTotalMmsuBytes = _CceWmtHCTotalMmsuBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 4),
    _CceWmtHCTotalMmsuBytes_Type()
)
cceWmtHCTotalMmsuBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmsuBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmsuBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmsuBytes.setDescription("Total number of bytes served through MMSU from WMT proxy/server.")
_CceWmtHCTotalMmstBytes_Type = Counter64
_CceWmtHCTotalMmstBytes_Object = MibScalar
cceWmtHCTotalMmstBytes = _CceWmtHCTotalMmstBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 5),
    _CceWmtHCTotalMmstBytes_Type()
)
cceWmtHCTotalMmstBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmstBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmstBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalMmstBytes.setDescription("Total number of bytes served through MMST from WMT proxy/server.")
_CceWmtHCTotalHttpBytes_Type = Counter64
_CceWmtHCTotalHttpBytes_Object = MibScalar
cceWmtHCTotalHttpBytes = _CceWmtHCTotalHttpBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 6),
    _CceWmtHCTotalHttpBytes_Type()
)
cceWmtHCTotalHttpBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalHttpBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalHttpBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalHttpBytes.setDescription("Total number of bytes served through HTTP from WMT proxy/server.")
_CceWmtHCTotalMulticastBytes_Type = Counter64
_CceWmtHCTotalMulticastBytes_Object = MibScalar
cceWmtHCTotalMulticastBytes = _CceWmtHCTotalMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 7),
    _CceWmtHCTotalMulticastBytes_Type()
)
cceWmtHCTotalMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalMulticastBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalMulticastBytes.setDescription("Total number of bytes served through multicast from WMT server.")
_CceWmtHCTotalRtspuBytes_Type = Counter64
_CceWmtHCTotalRtspuBytes_Object = MibScalar
cceWmtHCTotalRtspuBytes = _CceWmtHCTotalRtspuBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 8),
    _CceWmtHCTotalRtspuBytes_Type()
)
cceWmtHCTotalRtspuBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtspuBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtspuBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtspuBytes.setDescription("Total number of bytes served through RTSPU from WMT proxy/server.")
_CceWmtHCTotalRtsptBytes_Type = Counter64
_CceWmtHCTotalRtsptBytes_Object = MibScalar
cceWmtHCTotalRtsptBytes = _CceWmtHCTotalRtsptBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 2, 9),
    _CceWmtHCTotalRtsptBytes_Type()
)
cceWmtHCTotalRtsptBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtsptBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtsptBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceWmtHCTotalRtsptBytes.setDescription("Total number of bytes served through RTSPT from WMT proxy/server.")
_CceWmtPerf_ObjectIdentity = ObjectIdentity
cceWmtPerf = _CceWmtPerf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 3)
)
_CceWmtPerfConcurrentRequests_Type = Gauge32
_CceWmtPerfConcurrentRequests_Object = MibScalar
cceWmtPerfConcurrentRequests = _CceWmtPerfConcurrentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 3, 1),
    _CceWmtPerfConcurrentRequests_Type()
)
cceWmtPerfConcurrentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtPerfConcurrentRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtPerfConcurrentRequests.setDescription("Number of concurrent requests the WMT proxy/server is servicing at the current time.")
_CceWmtPerfKbitsPerSec_Type = Gauge32
_CceWmtPerfKbitsPerSec_Object = MibScalar
cceWmtPerfKbitsPerSec = _CceWmtPerfKbitsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 3, 2),
    _CceWmtPerfKbitsPerSec_Type()
)
cceWmtPerfKbitsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtPerfKbitsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtPerfKbitsPerSec.setUnits("Kbits-per-sec")
if mibBuilder.loadTexts:
    cceWmtPerfKbitsPerSec.setDescription("Kilobits per second to end-users served at the current time.")
_CceWmtPerfMulticastSessions_Type = Gauge32
_CceWmtPerfMulticastSessions_Object = MibScalar
cceWmtPerfMulticastSessions = _CceWmtPerfMulticastSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 3, 3),
    _CceWmtPerfMulticastSessions_Type()
)
cceWmtPerfMulticastSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastSessions.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastSessions.setDescription("Number of concurrent active multicast sessions at the current time.")
_CceWmtPerfMulticastKbitsPerSec_Type = Gauge32
_CceWmtPerfMulticastKbitsPerSec_Object = MibScalar
cceWmtPerfMulticastKbitsPerSec = _CceWmtPerfMulticastKbitsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 2, 3, 4),
    _CceWmtPerfMulticastKbitsPerSec_Type()
)
cceWmtPerfMulticastKbitsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastKbitsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastKbitsPerSec.setUnits("Kbits-per-sec")
if mibBuilder.loadTexts:
    cceWmtPerfMulticastKbitsPerSec.setDescription("Kilobits per second served through multicast at current time.")
_CceCseGroup_ObjectIdentity = ObjectIdentity
cceCseGroup = _CceCseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3)
)
_CceCseRequests_ObjectIdentity = ObjectIdentity
cceCseRequests = _CceCseRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 1)
)
_CceCseTotalRequests_Type = Counter32
_CceCseTotalRequests_Object = MibScalar
cceCseTotalRequests = _CceCseTotalRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 1, 1),
    _CceCseTotalRequests_Type()
)
cceCseTotalRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCseTotalRequests.setStatus("current")
if mibBuilder.loadTexts:
    cceCseTotalRequests.setDescription("Total number of end-user requests the Cisco Streaming Engine has received.")
_CceCseRequestPacketsServed_Type = Counter32
_CceCseRequestPacketsServed_Object = MibScalar
cceCseRequestPacketsServed = _CceCseRequestPacketsServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 1, 2),
    _CceCseRequestPacketsServed_Type()
)
cceCseRequestPacketsServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCseRequestPacketsServed.setStatus("current")
if mibBuilder.loadTexts:
    cceCseRequestPacketsServed.setUnits("packets")
if mibBuilder.loadTexts:
    cceCseRequestPacketsServed.setDescription("Total number of packets in the response served by the Cisco Streaming Engine.")
_CceCseRequestBytesServed_Type = Counter32
_CceCseRequestBytesServed_Object = MibScalar
cceCseRequestBytesServed = _CceCseRequestBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 1, 3),
    _CceCseRequestBytesServed_Type()
)
cceCseRequestBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCseRequestBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceCseRequestBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceCseRequestBytesServed.setDescription("Total number of bytes in the response served by the Cisco Streaming Engine.")
_CceCseHCRequests_ObjectIdentity = ObjectIdentity
cceCseHCRequests = _CceCseHCRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 2)
)
_CceCseHCRequestPacketsServed_Type = Counter64
_CceCseHCRequestPacketsServed_Object = MibScalar
cceCseHCRequestPacketsServed = _CceCseHCRequestPacketsServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 2, 1),
    _CceCseHCRequestPacketsServed_Type()
)
cceCseHCRequestPacketsServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCseHCRequestPacketsServed.setStatus("current")
if mibBuilder.loadTexts:
    cceCseHCRequestPacketsServed.setUnits("packets")
if mibBuilder.loadTexts:
    cceCseHCRequestPacketsServed.setDescription("Total number of packets in the response served by the Cisco Streaming Engine.")
_CceCseHCRequestBytesServed_Type = Counter64
_CceCseHCRequestBytesServed_Object = MibScalar
cceCseHCRequestBytesServed = _CceCseHCRequestBytesServed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 2, 2),
    _CceCseHCRequestBytesServed_Type()
)
cceCseHCRequestBytesServed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCseHCRequestBytesServed.setStatus("current")
if mibBuilder.loadTexts:
    cceCseHCRequestBytesServed.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceCseHCRequestBytesServed.setDescription("Total number of bytes in the response served by the Cisco Streaming Engine.")
_CceCsePerf_ObjectIdentity = ObjectIdentity
cceCsePerf = _CceCsePerf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 3)
)
_CceCsePerfConcurrentReqs_Type = Gauge32
_CceCsePerfConcurrentReqs_Object = MibScalar
cceCsePerfConcurrentReqs = _CceCsePerfConcurrentReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 3, 1),
    _CceCsePerfConcurrentReqs_Type()
)
cceCsePerfConcurrentReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCsePerfConcurrentReqs.setStatus("current")
if mibBuilder.loadTexts:
    cceCsePerfConcurrentReqs.setDescription("Number of concurrent requests the Cisco Streaming Engine is servicing at the current time.")
_CceCsePerfCurrentBandwidth_Type = Gauge32
_CceCsePerfCurrentBandwidth_Object = MibScalar
cceCsePerfCurrentBandwidth = _CceCsePerfCurrentBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 3, 3, 2),
    _CceCsePerfCurrentBandwidth_Type()
)
cceCsePerfCurrentBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceCsePerfCurrentBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cceCsePerfCurrentBandwidth.setUnits("Kbits")
if mibBuilder.loadTexts:
    cceCsePerfCurrentBandwidth.setDescription("The bandwidth reserved(Kilobits) for the current requests the Cisco Streaming Engine is serving.")
_CceRpGroup_ObjectIdentity = ObjectIdentity
cceRpGroup = _CceRpGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4)
)
_CceRpRequests_ObjectIdentity = ObjectIdentity
cceRpRequests = _CceRpRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1)
)
_CceRpTotalHits_Type = Counter32
_CceRpTotalHits_Object = MibScalar
cceRpTotalHits = _CceRpTotalHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 1),
    _CceRpTotalHits_Type()
)
cceRpTotalHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalHits.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalHits.setDescription("Total number of end-user requests whose response body was retrieved from the populated cache of the Real Proxy.")
_CceRpTotalMisses_Type = Counter32
_CceRpTotalMisses_Object = MibScalar
cceRpTotalMisses = _CceRpTotalMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 2),
    _CceRpTotalMisses_Type()
)
cceRpTotalMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalMisses.setDescription("Total number of end-user requests whose response body was retrieved from remote servers.")
_CceRpTotalVodPassThroughs_Type = Counter32
_CceRpTotalVodPassThroughs_Object = MibScalar
cceRpTotalVodPassThroughs = _CceRpTotalVodPassThroughs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 3),
    _CceRpTotalVodPassThroughs_Type()
)
cceRpTotalVodPassThroughs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalVodPassThroughs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalVodPassThroughs.setDescription("Total number of end-user VOD (Video On Demand) requests which cannot be cached by the Real Proxy.")
_CceRpTotalLiveSplitReqs_Type = Counter32
_CceRpTotalLiveSplitReqs_Object = MibScalar
cceRpTotalLiveSplitReqs = _CceRpTotalLiveSplitReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 4),
    _CceRpTotalLiveSplitReqs_Type()
)
cceRpTotalLiveSplitReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalLiveSplitReqs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalLiveSplitReqs.setDescription("Total number of end-user live requests for Real Proxy.")
_CceRpTotalLivePassThruSplitReqs_Type = Counter32
_CceRpTotalLivePassThruSplitReqs_Object = MibScalar
cceRpTotalLivePassThruSplitReqs = _CceRpTotalLivePassThruSplitReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 5),
    _CceRpTotalLivePassThruSplitReqs_Type()
)
cceRpTotalLivePassThruSplitReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalLivePassThruSplitReqs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalLivePassThruSplitReqs.setDescription("Total number of end-user live requests, which Real Proxy cannot split.")
_CceRpTotalIncomingBytes_Type = Counter32
_CceRpTotalIncomingBytes_Object = MibScalar
cceRpTotalIncomingBytes = _CceRpTotalIncomingBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 6),
    _CceRpTotalIncomingBytes_Type()
)
cceRpTotalIncomingBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalIncomingBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalIncomingBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceRpTotalIncomingBytes.setDescription("Total bytes received by the Real Proxy from remote servers.")
_CceRpTotalOutgoingBytes_Type = Counter32
_CceRpTotalOutgoingBytes_Object = MibScalar
cceRpTotalOutgoingBytes = _CceRpTotalOutgoingBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 1, 7),
    _CceRpTotalOutgoingBytes_Type()
)
cceRpTotalOutgoingBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpTotalOutgoingBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceRpTotalOutgoingBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceRpTotalOutgoingBytes.setDescription("Total bytes sent by the Real Proxy to end-users.")
_CceRpHCRequests_ObjectIdentity = ObjectIdentity
cceRpHCRequests = _CceRpHCRequests_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2)
)
_CceRpHCTotalHits_Type = Counter64
_CceRpHCTotalHits_Object = MibScalar
cceRpHCTotalHits = _CceRpHCTotalHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 1),
    _CceRpHCTotalHits_Type()
)
cceRpHCTotalHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalHits.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalHits.setDescription("Total number of end-user requests whose response body was retrieved from the populated cache of the Real Proxy.")
_CceRpHCTotalMisses_Type = Counter64
_CceRpHCTotalMisses_Object = MibScalar
cceRpHCTotalMisses = _CceRpHCTotalMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 2),
    _CceRpHCTotalMisses_Type()
)
cceRpHCTotalMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalMisses.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalMisses.setDescription("Total number of end-user requests whose response body was retrieved from remote servers.")
_CceRpHCTotalVodPassThroughs_Type = Counter64
_CceRpHCTotalVodPassThroughs_Object = MibScalar
cceRpHCTotalVodPassThroughs = _CceRpHCTotalVodPassThroughs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 3),
    _CceRpHCTotalVodPassThroughs_Type()
)
cceRpHCTotalVodPassThroughs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalVodPassThroughs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalVodPassThroughs.setDescription("Total number of end-user VOD (Video On Demand) requests which cannot be cached by the Real Proxy.")
_CceRpHCTotalLiveSplitReqs_Type = Counter64
_CceRpHCTotalLiveSplitReqs_Object = MibScalar
cceRpHCTotalLiveSplitReqs = _CceRpHCTotalLiveSplitReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 4),
    _CceRpHCTotalLiveSplitReqs_Type()
)
cceRpHCTotalLiveSplitReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalLiveSplitReqs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalLiveSplitReqs.setDescription("Total number of end-user live requests for Real Proxy.")
_CceRpHCTotalLivePassThruSplitReqs_Type = Counter64
_CceRpHCTotalLivePassThruSplitReqs_Object = MibScalar
cceRpHCTotalLivePassThruSplitReqs = _CceRpHCTotalLivePassThruSplitReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 5),
    _CceRpHCTotalLivePassThruSplitReqs_Type()
)
cceRpHCTotalLivePassThruSplitReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalLivePassThruSplitReqs.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalLivePassThruSplitReqs.setDescription("Total number of end-user live requests, which Real Proxy cannot split.")
_CceRpHCTotalIncomingBytes_Type = Counter64
_CceRpHCTotalIncomingBytes_Object = MibScalar
cceRpHCTotalIncomingBytes = _CceRpHCTotalIncomingBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 6),
    _CceRpHCTotalIncomingBytes_Type()
)
cceRpHCTotalIncomingBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalIncomingBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalIncomingBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceRpHCTotalIncomingBytes.setDescription("Total bytes received by the Real Proxy from remote servers.")
_CceRpHCTotalOutgoingBytes_Type = Counter64
_CceRpHCTotalOutgoingBytes_Object = MibScalar
cceRpHCTotalOutgoingBytes = _CceRpHCTotalOutgoingBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 4, 2, 7),
    _CceRpHCTotalOutgoingBytes_Type()
)
cceRpHCTotalOutgoingBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceRpHCTotalOutgoingBytes.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCTotalOutgoingBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cceRpHCTotalOutgoingBytes.setDescription("Total bytes sent by the Real Proxy to end-users.")
_CceNotificationInfo_ObjectIdentity = ObjectIdentity
cceNotificationInfo = _CceNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 5)
)


class _CceFailedDiskName_Type(OctetString):
    """Custom type cceFailedDiskName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CceFailedDiskName_Type.__name__ = "OctetString"
_CceFailedDiskName_Object = MibScalar
cceFailedDiskName = _CceFailedDiskName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 5, 1),
    _CceFailedDiskName_Type()
)
cceFailedDiskName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cceFailedDiskName.setStatus("current")
if mibBuilder.loadTexts:
    cceFailedDiskName.setDescription("The Name of the disk on which disk-failure event occurred.")
_CceAlarmGroup_ObjectIdentity = ObjectIdentity
cceAlarmGroup = _CceAlarmGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6)
)
_CceAlarmHistory_ObjectIdentity = ObjectIdentity
cceAlarmHistory = _CceAlarmHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1)
)


class _CceAlarmHistTableSize_Type(Integer32):
    """Custom type cceAlarmHistTableSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CceAlarmHistTableSize_Type.__name__ = "Integer32"
_CceAlarmHistTableSize_Object = MibScalar
cceAlarmHistTableSize = _CceAlarmHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 1),
    _CceAlarmHistTableSize_Type()
)
cceAlarmHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cceAlarmHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistTableSize.setDescription("This object specifies the number of entries that the cceAlarmHistTable can contain. When a alarm gets generated, and the capacity of the cceAlarmHistTable has reached the value specified by this object, then the agent deletes the oldest entity in order to accommodate the new entry. A value of '0' prevents any history from being retained. ")
_CceAlarmHistTable_Object = MibTable
cceAlarmHistTable = _CceAlarmHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2)
)
if mibBuilder.loadTexts:
    cceAlarmHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistTable.setDescription("This table contains a history of cceAlarmIndicate and cceAlarmClear traps generated by the agent.")
_CceAlarmHistEntry_Object = MibTableRow
cceAlarmHistEntry = _CceAlarmHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1)
)
cceAlarmHistEntry.setIndexNames(
    (0, "CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistIndex"),
)
if mibBuilder.loadTexts:
    cceAlarmHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistEntry.setDescription("The information conveyed by a cceAlarmIndicate or cceAlarmClear trap.")
_CceAlarmHistIndex_Type = Unsigned32
_CceAlarmHistIndex_Object = MibTableColumn
cceAlarmHistIndex = _CceAlarmHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 1),
    _CceAlarmHistIndex_Type()
)
cceAlarmHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cceAlarmHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistIndex.setDescription("An integer value uniquely identifying the entry in the table. The value of this object starts at '1' and monotonically increases for each alarm condition transition monitored by the agent. If the value of this object is '4294967295', the agent will reset it to '1' upon monitoring the next alarm condition transition.")
_CceAlarmHistId_Type = Unsigned32
_CceAlarmHistId_Object = MibTableColumn
cceAlarmHistId = _CceAlarmHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 2),
    _CceAlarmHistId_Type()
)
cceAlarmHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistId.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistId.setDescription("This object specifies the type of alarm generated. Each error condition is mapped to an unique alarm-id.")
_CceAlarmHistModuleId_Type = Unsigned32
_CceAlarmHistModuleId_Object = MibTableColumn
cceAlarmHistModuleId = _CceAlarmHistModuleId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 3),
    _CceAlarmHistModuleId_Type()
)
cceAlarmHistModuleId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistModuleId.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistModuleId.setDescription("This object specifies a ACNS Module-Id which generated the alarm.")


class _CceAlarmHistType_Type(Integer32):
    """Custom type cceAlarmHistType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("raised", 1),
          ("cleared", 2))
    )


_CceAlarmHistType_Type.__name__ = "Integer32"
_CceAlarmHistType_Object = MibTableColumn
cceAlarmHistType = _CceAlarmHistType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 4),
    _CceAlarmHistType_Type()
)
cceAlarmHistType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistType.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistType.setDescription("This object specifies whether the agent created the entry as the result of an alarm being Raised or cleared.")


class _CceAlarmHistCategory_Type(Integer32):
    """Custom type cceAlarmHistCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CceAlarmHistCategory_Type.__name__ = "Integer32"
_CceAlarmHistCategory_Object = MibTableColumn
cceAlarmHistCategory = _CceAlarmHistCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 5),
    _CceAlarmHistCategory_Type()
)
cceAlarmHistCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistCategory.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistCategory.setDescription("This object specifies the probable cause that caused the alarm to be generated.")
_CceAlarmHistSeverity_Type = AlarmSeverity
_CceAlarmHistSeverity_Object = MibTableColumn
cceAlarmHistSeverity = _CceAlarmHistSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 6),
    _CceAlarmHistSeverity_Type()
)
cceAlarmHistSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistSeverity.setDescription("This object specifies the severity of the alarm generated.")


class _CceAlarmHistInfo_Type(OctetString):
    """Custom type cceAlarmHistInfo based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CceAlarmHistInfo_Type.__name__ = "OctetString"
_CceAlarmHistInfo_Object = MibTableColumn
cceAlarmHistInfo = _CceAlarmHistInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 7),
    _CceAlarmHistInfo_Type()
)
cceAlarmHistInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistInfo.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistInfo.setDescription("This object specifies a human-readable message describing the alarm.")
_CceAlarmHistTimeStamp_Type = TimeStamp
_CceAlarmHistTimeStamp_Object = MibTableColumn
cceAlarmHistTimeStamp = _CceAlarmHistTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 1, 2, 1, 8),
    _CceAlarmHistTimeStamp_Type()
)
cceAlarmHistTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmHistTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmHistTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the alarm was generated.")
_CceAlarmMonitoring_ObjectIdentity = ObjectIdentity
cceAlarmMonitoring = _CceAlarmMonitoring_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 2)
)
_CceAlarmCriticalCount_Type = Gauge32
_CceAlarmCriticalCount_Object = MibScalar
cceAlarmCriticalCount = _CceAlarmCriticalCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 2, 1),
    _CceAlarmCriticalCount_Type()
)
cceAlarmCriticalCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmCriticalCount.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmCriticalCount.setDescription("The value of this object specifies the number of alarms currently raised with a severity of 'critical'.")
_CceAlarmMajorCount_Type = Gauge32
_CceAlarmMajorCount_Object = MibScalar
cceAlarmMajorCount = _CceAlarmMajorCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 2, 2),
    _CceAlarmMajorCount_Type()
)
cceAlarmMajorCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmMajorCount.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmMajorCount.setDescription("The value of this object specifies the number of alarms currently raised with a severity of 'major'.")
_CceAlarmMinorCount_Type = Gauge32
_CceAlarmMinorCount_Object = MibScalar
cceAlarmMinorCount = _CceAlarmMinorCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 1, 6, 2, 3),
    _CceAlarmMinorCount_Type()
)
cceAlarmMinorCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cceAlarmMinorCount.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmMinorCount.setDescription("The value of this object specifies the number of alarms currently raised with a severity of 'minor'.")
_CiscoContentEngineMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBNotificationPrefix = _CiscoContentEngineMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2)
)
_CiscoContentEngineMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBNotifications = _CiscoContentEngineMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0)
)
_CiscoContentEngineMIBConformance_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBConformance = _CiscoContentEngineMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3)
)
_CiscoContentEngineMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBCompliances = _CiscoContentEngineMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 1)
)
_CiscoContentEngineMIBGroups_ObjectIdentity = ObjectIdentity
ciscoContentEngineMIBGroups = _CiscoContentEngineMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2)
)

# Managed Objects groups

cceHttpReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 1)
)
cceHttpReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsNoCacheTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsClientErrorTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsServerErrorTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBlocked"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesServedHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesServedMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsImsInmTotalCache"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsImsInmTotalReval"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesClientIn"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesClientOut"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesServerIn"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpRequestsBytesServerOut"))
)
if mibBuilder.loadTexts:
    cceHttpReqGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpReqGroup.setDescription("HTTP proxy request group with low capacity Counter32 objects.")

cceHttpHCReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 2)
)
cceHttpHCReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsNoCacheTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsClientErrorTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsServerErrorTotal"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBlocked"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesServedHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesServedMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsImsInmTotalCache"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsImsInmTotalReval"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesClientIn"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesClientOut"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesServerIn"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCRequestsBytesServerOut"))
)
if mibBuilder.loadTexts:
    cceHttpHCReqGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpHCReqGroup.setDescription("HTTP proxy request group with high capacity Counter64 objects.")

cceHttpPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 3)
)
cceHttpPerfGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfSamplingTime"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfReqPerSec"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfBytesPerSec"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfServiceTime"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfHitServiceTime"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfMissServiceTime"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfObjectSize"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfCpuLoad"))
)
if mibBuilder.loadTexts:
    cceHttpPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceHttpPerfGroup.setDescription("HTTP proxy performance group.")

cceWmtReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 5)
)
cceWmtReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalClientErrors"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalServerErrors"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtBlockedRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestHitsBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestMissesBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalLiveRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtLiveRequestBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmsuRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmsuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmstRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmstBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalHttpRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalHttpBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMulticastBytes"))
)
if mibBuilder.loadTexts:
    cceWmtReqGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cceWmtReqGroup.setDescription("A collection of objects providing request statistics of WMT proxy and server.")

cceWmtHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 6)
)
cceWmtHCGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCRequestHitsBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCRequestMissesBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCLiveRequestBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMmsuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMmstBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalHttpBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMulticastBytes"))
)
if mibBuilder.loadTexts:
    cceWmtHCGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cceWmtHCGroup.setDescription("A collection of 64-bit WMT counters")

cceWmtPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 7)
)
cceWmtPerfGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfConcurrentRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfKbitsPerSec"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfMulticastSessions"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfMulticastKbitsPerSec"))
)
if mibBuilder.loadTexts:
    cceWmtPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtPerfGroup.setDescription("A collection of objects providing performance statistics of WMT proxy and server.")

cceCseReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 8)
)
cceCseReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceCseTotalRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseRequestPacketsServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseRequestBytesServed"))
)
if mibBuilder.loadTexts:
    cceCseReqGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceCseReqGroup.setDescription("A collection of objects providing request statistics of a Cisco Streaming Engine.")

cceCseHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 9)
)
cceCseHCGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceCseHCRequestPacketsServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseHCRequestBytesServed"))
)
if mibBuilder.loadTexts:
    cceCseHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceCseHCGroup.setDescription("A collection of 64 bit counters.")

cceCsePerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 10)
)
cceCsePerfGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceCsePerfConcurrentReqs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCsePerfCurrentBandwidth"))
)
if mibBuilder.loadTexts:
    cceCsePerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceCsePerfGroup.setDescription("A collection of objects providing performance statistics of a Cisco Streaming Engine.")

cceRpReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 11)
)
cceRpReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalVodPassThroughs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalLiveSplitReqs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalLivePassThruSplitReqs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalIncomingBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpTotalOutgoingBytes"))
)
if mibBuilder.loadTexts:
    cceRpReqGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceRpReqGroup.setDescription("A collection of objects providing request statistics of a Real Proxy.")

cceRpHCReqGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 12)
)
cceRpHCReqGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalVodPassThroughs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalLiveSplitReqs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalLivePassThruSplitReqs"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalIncomingBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCTotalOutgoingBytes"))
)
if mibBuilder.loadTexts:
    cceRpHCReqGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceRpHCReqGroup.setDescription("A collection of 64-bit Real Proxy counters")

cceAlarmInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 14)
)
cceAlarmInfoGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmCriticalCount"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMajorCount"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMinorCount"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTableSize"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistSeverity"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistType"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceAlarmInfoGroup.setDescription("A collection of objects which provides info about Cisco Content Engine alarms.")

cceNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 15)
)
cceNotificationInfoGroup.setObjects(
    ("CISCO-CONTENT-ENGINE-MIB", "cceFailedDiskName")
)
if mibBuilder.loadTexts:
    cceNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cceNotificationInfoGroup.setDescription("A collection of objects which provides info about notifications.")

cceWmtReqGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 16)
)
cceWmtReqGroupRev1.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalClientErrors"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalServerErrors"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtBlockedRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestHits"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestMisses"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestHitsBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtRequestMissesBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalLiveRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtLiveRequestBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmsuRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmsuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmstRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMmstBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalHttpRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalHttpBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRtspuRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRtspuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRtsptRequests"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalRtsptBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtTotalMulticastBytes"))
)
if mibBuilder.loadTexts:
    cceWmtReqGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtReqGroupRev1.setDescription("A collection of objects providing request statistics of WMT proxy and server.")

cceWmtHCGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 17)
)
cceWmtHCGroupRev1.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCRequestHitsBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCRequestMissesBytesServed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCLiveRequestBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMmsuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMmstBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalHttpBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalRtspuBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalRtsptBytes"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCTotalMulticastBytes"))
)
if mibBuilder.loadTexts:
    cceWmtHCGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cceWmtHCGroupRev1.setDescription("A collection of 64-bit WMT counters")


# Notification objects

ciscoContentEngineReadDiskError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 1)
)
if mibBuilder.loadTexts:
    ciscoContentEngineReadDiskError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineReadDiskError.setDescription("First read error occurred on the disk that is being accessed. Additional information about the error is logged to syslog.")

ciscoContentEngineWriteDiskError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 2)
)
if mibBuilder.loadTexts:
    ciscoContentEngineWriteDiskError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineWriteDiskError.setDescription("First write error occurred on the disk that is being accessed. Additional information about the error is logged to syslog.")

ciscoContentEngineWriteTransFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 3)
)
if mibBuilder.loadTexts:
    ciscoContentEngineWriteTransFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineWriteTransFailed.setDescription("Failed writing to working transaction log located in /local1/working.log. Possible causes are system errors or the log having been removed.")

ciscoContentEngineDataDiskFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 4)
)
if mibBuilder.loadTexts:
    ciscoContentEngineDataDiskFailed.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineDataDiskFailed.setDescription("A Content Engine data drive failed. Additional information about the error is logged to syslog.")

ciscoContentEngineOverloadBypass = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 5)
)
if mibBuilder.loadTexts:
    ciscoContentEngineOverloadBypass.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineOverloadBypass.setDescription("A high watermark of percentage of capacity for transparent requests redirected to the Content Engine via WCCP (Web Cache Control Protocol) has been reached. Subsequent WCCP requests are rejected and forwarded to the Origin Server until the utilization falls below a low watermark.")

ciscoContentEngineDiskFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 6)
)
ciscoContentEngineDiskFailed.setObjects(
    ("CISCO-CONTENT-ENGINE-MIB", "cceFailedDiskName")
)
if mibBuilder.loadTexts:
    ciscoContentEngineDiskFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineDiskFailed.setDescription("A Content Engine data drive failed. This object supersedes ciscoContentEngineDataDiskFailed. Additional information about the error is logged to syslog.")

cceAlarmCriticalRaised = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 7)
)
cceAlarmCriticalRaised.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmCriticalRaised.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmCriticalRaised.setDescription("The Agent generates this trap when any module raises a Critical alarm.")

cceAlarmCriticalCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 8)
)
cceAlarmCriticalCleared.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmCriticalCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmCriticalCleared.setDescription("The Agent generates this trap when any module clears a Critical alarm.")

cceAlarmMajorRaised = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 9)
)
cceAlarmMajorRaised.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmMajorRaised.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmMajorRaised.setDescription("The Agent generates this trap when any module raises a Major alarm.")

cceAlarmMajorCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 10)
)
cceAlarmMajorCleared.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmMajorCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmMajorCleared.setDescription("The Agent generates this trap when any module clears a Major alarm.")

cceAlarmMinorRaised = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 11)
)
cceAlarmMinorRaised.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmMinorRaised.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmMinorRaised.setDescription("The Agent generates this trap when any module raises a Minor alarm.")

cceAlarmMinorCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 2, 0, 12)
)
cceAlarmMinorCleared.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistModuleId"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistCategory"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistInfo"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmHistTimeStamp"))
)
if mibBuilder.loadTexts:
    cceAlarmMinorCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceAlarmMinorCleared.setDescription("The Agent generates this trap when any module clears a Minor alarm.")


# Notifications groups

cceNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 4)
)
cceNotificationGroup.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineReadDiskError"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineWriteDiskError"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineWriteTransFailed"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineDataDiskFailed"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineOverloadBypass"))
)
if mibBuilder.loadTexts:
    cceNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cceNotificationGroup.setDescription("A collection of notifications used for monitoring errors.")

cceNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 2, 13)
)
cceNotificationGroupRev1.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineReadDiskError"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineWriteDiskError"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineWriteTransFailed"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineOverloadBypass"),
        ("CISCO-CONTENT-ENGINE-MIB", "ciscoContentEngineDiskFailed"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmCriticalRaised"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmCriticalCleared"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMajorRaised"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMajorCleared"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMinorRaised"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmMinorCleared"))
)
if mibBuilder.loadTexts:
    cceNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cceNotificationGroupRev1.setDescription("A collection of notifications used for monitoring errors.")


# Agent capabilities


# Module compliance

ciscoContentEngineMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 1, 1)
)
ciscoContentEngineMIBCompliance.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfGroup"))
)
if mibBuilder.loadTexts:
    ciscoContentEngineMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineMIBCompliance.setDescription("The compliance statement for Cisco Systems entities which implement the Content Engine applications.")

ciscoContentEngineMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 1, 2)
)
ciscoContentEngineMIBComplianceRev1.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseHCGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCsePerfGroup"))
)
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev1.setDescription("The compliance statement for Cisco Systems entities which implement the Content Engine applications.")

ciscoContentEngineMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 1, 3)
)
ciscoContentEngineMIBComplianceRev2.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseHCGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCsePerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmInfoGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceNotificationGroupRev1"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceNotificationInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev2.setDescription("The compliance statement for Cisco Systems entities which implement the Content Engine applications.")

ciscoContentEngineMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 178, 3, 1, 4)
)
ciscoContentEngineMIBComplianceRev3.setObjects(
      *(("CISCO-CONTENT-ENGINE-MIB", "cceHttpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpPerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCseHCGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceCsePerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtReqGroupRev1"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtPerfGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceWmtHCGroupRev1"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceAlarmInfoGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceHttpHCReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceRpHCReqGroup"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceNotificationGroupRev1"),
        ("CISCO-CONTENT-ENGINE-MIB", "cceNotificationInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoContentEngineMIBComplianceRev3.setDescription("The compliance statement for Cisco Systems entities which implement the Content Engine applications.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTENT-ENGINE-MIB",
    **{"AlarmSeverity": AlarmSeverity,
       "ciscoContentEngineMIB": ciscoContentEngineMIB,
       "ciscoContentEngineMIBObjects": ciscoContentEngineMIBObjects,
       "cceHttpGroup": cceHttpGroup,
       "cceHttpRequests": cceHttpRequests,
       "cceHttpRequestsTotal": cceHttpRequestsTotal,
       "cceHttpRequestsNoCacheTotal": cceHttpRequestsNoCacheTotal,
       "cceHttpRequestsClientErrorTotal": cceHttpRequestsClientErrorTotal,
       "cceHttpRequestsServerErrorTotal": cceHttpRequestsServerErrorTotal,
       "cceHttpRequestsBlocked": cceHttpRequestsBlocked,
       "cceHttpRequestsHits": cceHttpRequestsHits,
       "cceHttpRequestsMisses": cceHttpRequestsMisses,
       "cceHttpRequestsBytesServedHits": cceHttpRequestsBytesServedHits,
       "cceHttpRequestsBytesServedMisses": cceHttpRequestsBytesServedMisses,
       "cceHttpRequestsImsInmTotalCache": cceHttpRequestsImsInmTotalCache,
       "cceHttpRequestsImsInmTotalReval": cceHttpRequestsImsInmTotalReval,
       "cceHttpRequestsBytesClientIn": cceHttpRequestsBytesClientIn,
       "cceHttpRequestsBytesClientOut": cceHttpRequestsBytesClientOut,
       "cceHttpRequestsBytesServerIn": cceHttpRequestsBytesServerIn,
       "cceHttpRequestsBytesServerOut": cceHttpRequestsBytesServerOut,
       "cceHttpHCRequestsTotal": cceHttpHCRequestsTotal,
       "cceHttpHCRequestsNoCacheTotal": cceHttpHCRequestsNoCacheTotal,
       "cceHttpHCRequestsClientErrorTotal": cceHttpHCRequestsClientErrorTotal,
       "cceHttpHCRequestsServerErrorTotal": cceHttpHCRequestsServerErrorTotal,
       "cceHttpHCRequestsBlocked": cceHttpHCRequestsBlocked,
       "cceHttpHCRequestsHits": cceHttpHCRequestsHits,
       "cceHttpHCRequestsMisses": cceHttpHCRequestsMisses,
       "cceHttpHCRequestsBytesServedHits": cceHttpHCRequestsBytesServedHits,
       "cceHttpHCRequestsBytesServedMisses": cceHttpHCRequestsBytesServedMisses,
       "cceHttpHCRequestsImsInmTotalCache": cceHttpHCRequestsImsInmTotalCache,
       "cceHttpHCRequestsImsInmTotalReval": cceHttpHCRequestsImsInmTotalReval,
       "cceHttpHCRequestsBytesClientIn": cceHttpHCRequestsBytesClientIn,
       "cceHttpHCRequestsBytesClientOut": cceHttpHCRequestsBytesClientOut,
       "cceHttpHCRequestsBytesServerIn": cceHttpHCRequestsBytesServerIn,
       "cceHttpHCRequestsBytesServerOut": cceHttpHCRequestsBytesServerOut,
       "cceHttpPerf": cceHttpPerf,
       "cceHttpPerfSamplingTime": cceHttpPerfSamplingTime,
       "cceHttpPerfReqPerSec": cceHttpPerfReqPerSec,
       "cceHttpPerfBytesPerSec": cceHttpPerfBytesPerSec,
       "cceHttpPerfServiceTime": cceHttpPerfServiceTime,
       "cceHttpPerfHitServiceTime": cceHttpPerfHitServiceTime,
       "cceHttpPerfMissServiceTime": cceHttpPerfMissServiceTime,
       "cceHttpPerfObjectSize": cceHttpPerfObjectSize,
       "cceHttpPerfCpuLoad": cceHttpPerfCpuLoad,
       "cceWmtGroup": cceWmtGroup,
       "cceWmtRequests": cceWmtRequests,
       "cceWmtTotalRequests": cceWmtTotalRequests,
       "cceWmtTotalClientErrors": cceWmtTotalClientErrors,
       "cceWmtTotalServerErrors": cceWmtTotalServerErrors,
       "cceWmtBlockedRequests": cceWmtBlockedRequests,
       "cceWmtRequestHits": cceWmtRequestHits,
       "cceWmtRequestMisses": cceWmtRequestMisses,
       "cceWmtRequestHitsBytesServed": cceWmtRequestHitsBytesServed,
       "cceWmtRequestMissesBytesServed": cceWmtRequestMissesBytesServed,
       "cceWmtTotalLiveRequests": cceWmtTotalLiveRequests,
       "cceWmtLiveRequestBytes": cceWmtLiveRequestBytes,
       "cceWmtTotalMmsuRequests": cceWmtTotalMmsuRequests,
       "cceWmtTotalMmsuBytes": cceWmtTotalMmsuBytes,
       "cceWmtTotalMmstRequests": cceWmtTotalMmstRequests,
       "cceWmtTotalMmstBytes": cceWmtTotalMmstBytes,
       "cceWmtTotalHttpRequests": cceWmtTotalHttpRequests,
       "cceWmtTotalHttpBytes": cceWmtTotalHttpBytes,
       "cceWmtTotalMulticastBytes": cceWmtTotalMulticastBytes,
       "cceWmtTotalRtspuRequests": cceWmtTotalRtspuRequests,
       "cceWmtTotalRtspuBytes": cceWmtTotalRtspuBytes,
       "cceWmtTotalRtsptRequests": cceWmtTotalRtsptRequests,
       "cceWmtTotalRtsptBytes": cceWmtTotalRtsptBytes,
       "cceWmtHCRequests": cceWmtHCRequests,
       "cceWmtHCRequestHitsBytesServed": cceWmtHCRequestHitsBytesServed,
       "cceWmtHCRequestMissesBytesServed": cceWmtHCRequestMissesBytesServed,
       "cceWmtHCLiveRequestBytes": cceWmtHCLiveRequestBytes,
       "cceWmtHCTotalMmsuBytes": cceWmtHCTotalMmsuBytes,
       "cceWmtHCTotalMmstBytes": cceWmtHCTotalMmstBytes,
       "cceWmtHCTotalHttpBytes": cceWmtHCTotalHttpBytes,
       "cceWmtHCTotalMulticastBytes": cceWmtHCTotalMulticastBytes,
       "cceWmtHCTotalRtspuBytes": cceWmtHCTotalRtspuBytes,
       "cceWmtHCTotalRtsptBytes": cceWmtHCTotalRtsptBytes,
       "cceWmtPerf": cceWmtPerf,
       "cceWmtPerfConcurrentRequests": cceWmtPerfConcurrentRequests,
       "cceWmtPerfKbitsPerSec": cceWmtPerfKbitsPerSec,
       "cceWmtPerfMulticastSessions": cceWmtPerfMulticastSessions,
       "cceWmtPerfMulticastKbitsPerSec": cceWmtPerfMulticastKbitsPerSec,
       "cceCseGroup": cceCseGroup,
       "cceCseRequests": cceCseRequests,
       "cceCseTotalRequests": cceCseTotalRequests,
       "cceCseRequestPacketsServed": cceCseRequestPacketsServed,
       "cceCseRequestBytesServed": cceCseRequestBytesServed,
       "cceCseHCRequests": cceCseHCRequests,
       "cceCseHCRequestPacketsServed": cceCseHCRequestPacketsServed,
       "cceCseHCRequestBytesServed": cceCseHCRequestBytesServed,
       "cceCsePerf": cceCsePerf,
       "cceCsePerfConcurrentReqs": cceCsePerfConcurrentReqs,
       "cceCsePerfCurrentBandwidth": cceCsePerfCurrentBandwidth,
       "cceRpGroup": cceRpGroup,
       "cceRpRequests": cceRpRequests,
       "cceRpTotalHits": cceRpTotalHits,
       "cceRpTotalMisses": cceRpTotalMisses,
       "cceRpTotalVodPassThroughs": cceRpTotalVodPassThroughs,
       "cceRpTotalLiveSplitReqs": cceRpTotalLiveSplitReqs,
       "cceRpTotalLivePassThruSplitReqs": cceRpTotalLivePassThruSplitReqs,
       "cceRpTotalIncomingBytes": cceRpTotalIncomingBytes,
       "cceRpTotalOutgoingBytes": cceRpTotalOutgoingBytes,
       "cceRpHCRequests": cceRpHCRequests,
       "cceRpHCTotalHits": cceRpHCTotalHits,
       "cceRpHCTotalMisses": cceRpHCTotalMisses,
       "cceRpHCTotalVodPassThroughs": cceRpHCTotalVodPassThroughs,
       "cceRpHCTotalLiveSplitReqs": cceRpHCTotalLiveSplitReqs,
       "cceRpHCTotalLivePassThruSplitReqs": cceRpHCTotalLivePassThruSplitReqs,
       "cceRpHCTotalIncomingBytes": cceRpHCTotalIncomingBytes,
       "cceRpHCTotalOutgoingBytes": cceRpHCTotalOutgoingBytes,
       "cceNotificationInfo": cceNotificationInfo,
       "cceFailedDiskName": cceFailedDiskName,
       "cceAlarmGroup": cceAlarmGroup,
       "cceAlarmHistory": cceAlarmHistory,
       "cceAlarmHistTableSize": cceAlarmHistTableSize,
       "cceAlarmHistTable": cceAlarmHistTable,
       "cceAlarmHistEntry": cceAlarmHistEntry,
       "cceAlarmHistIndex": cceAlarmHistIndex,
       "cceAlarmHistId": cceAlarmHistId,
       "cceAlarmHistModuleId": cceAlarmHistModuleId,
       "cceAlarmHistType": cceAlarmHistType,
       "cceAlarmHistCategory": cceAlarmHistCategory,
       "cceAlarmHistSeverity": cceAlarmHistSeverity,
       "cceAlarmHistInfo": cceAlarmHistInfo,
       "cceAlarmHistTimeStamp": cceAlarmHistTimeStamp,
       "cceAlarmMonitoring": cceAlarmMonitoring,
       "cceAlarmCriticalCount": cceAlarmCriticalCount,
       "cceAlarmMajorCount": cceAlarmMajorCount,
       "cceAlarmMinorCount": cceAlarmMinorCount,
       "ciscoContentEngineMIBNotificationPrefix": ciscoContentEngineMIBNotificationPrefix,
       "ciscoContentEngineMIBNotifications": ciscoContentEngineMIBNotifications,
       "ciscoContentEngineReadDiskError": ciscoContentEngineReadDiskError,
       "ciscoContentEngineWriteDiskError": ciscoContentEngineWriteDiskError,
       "ciscoContentEngineWriteTransFailed": ciscoContentEngineWriteTransFailed,
       "ciscoContentEngineDataDiskFailed": ciscoContentEngineDataDiskFailed,
       "ciscoContentEngineOverloadBypass": ciscoContentEngineOverloadBypass,
       "ciscoContentEngineDiskFailed": ciscoContentEngineDiskFailed,
       "cceAlarmCriticalRaised": cceAlarmCriticalRaised,
       "cceAlarmCriticalCleared": cceAlarmCriticalCleared,
       "cceAlarmMajorRaised": cceAlarmMajorRaised,
       "cceAlarmMajorCleared": cceAlarmMajorCleared,
       "cceAlarmMinorRaised": cceAlarmMinorRaised,
       "cceAlarmMinorCleared": cceAlarmMinorCleared,
       "ciscoContentEngineMIBConformance": ciscoContentEngineMIBConformance,
       "ciscoContentEngineMIBCompliances": ciscoContentEngineMIBCompliances,
       "ciscoContentEngineMIBCompliance": ciscoContentEngineMIBCompliance,
       "ciscoContentEngineMIBComplianceRev1": ciscoContentEngineMIBComplianceRev1,
       "ciscoContentEngineMIBComplianceRev2": ciscoContentEngineMIBComplianceRev2,
       "ciscoContentEngineMIBComplianceRev3": ciscoContentEngineMIBComplianceRev3,
       "ciscoContentEngineMIBGroups": ciscoContentEngineMIBGroups,
       "cceHttpReqGroup": cceHttpReqGroup,
       "cceHttpHCReqGroup": cceHttpHCReqGroup,
       "cceHttpPerfGroup": cceHttpPerfGroup,
       "cceNotificationGroup": cceNotificationGroup,
       "cceWmtReqGroup": cceWmtReqGroup,
       "cceWmtHCGroup": cceWmtHCGroup,
       "cceWmtPerfGroup": cceWmtPerfGroup,
       "cceCseReqGroup": cceCseReqGroup,
       "cceCseHCGroup": cceCseHCGroup,
       "cceCsePerfGroup": cceCsePerfGroup,
       "cceRpReqGroup": cceRpReqGroup,
       "cceRpHCReqGroup": cceRpHCReqGroup,
       "cceNotificationGroupRev1": cceNotificationGroupRev1,
       "cceAlarmInfoGroup": cceAlarmInfoGroup,
       "cceNotificationInfoGroup": cceNotificationInfoGroup,
       "cceWmtReqGroupRev1": cceWmtReqGroupRev1,
       "cceWmtHCGroupRev1": cceWmtHCGroupRev1}
)
