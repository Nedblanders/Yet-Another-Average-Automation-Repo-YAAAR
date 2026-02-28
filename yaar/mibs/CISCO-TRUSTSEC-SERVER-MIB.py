# SNMP MIB module (CISCO-TRUSTSEC-SERVER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-SERVER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:23 2026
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

(CtsAcsAuthorityIdentity,) = mibBuilder.importSymbols(
    "CISCO-TRUSTSEC-TC-MIB",
    "CtsAcsAuthorityIdentity")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoTrustSecServerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741)
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIB.setRevisions(
        ("2011-12-07 00:00",
         "2010-06-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIB.setLastUpdated("201112070000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIB.setDescription("This MIB module defines management objects for configuration and monitoring of the AAA servers in Cisco Trusted Security environment. Glossary: AAA - Authentication, Authorization, Accounting PAC - Protected Access Credential RADIUS - Remote Authentication Dial In User Service TrustSec - Cisco Trusted Security system TrustSec seed device: The seed devices is the one which has the AAA server address manually configured. All devices that connect to the seed device obtain the AAA server addresses via authentication and authorization.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTrustSecServerMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTrustSecServerMIBNotifs = _CiscoTrustSecServerMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 0)
)
_CiscoTrustSecServerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTrustSecServerMIBObjects = _CiscoTrustSecServerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1)
)
_CtsvGlobalServerConfigObjects_ObjectIdentity = ObjectIdentity
ctsvGlobalServerConfigObjects = _CtsvGlobalServerConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1)
)
_CtsvAuthorizationList_Type = SnmpAdminString
_CtsvAuthorizationList_Object = MibScalar
ctsvAuthorizationList = _CtsvAuthorizationList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 1),
    _CtsvAuthorizationList_Type()
)
ctsvAuthorizationList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvAuthorizationList.setStatus("current")
if mibBuilder.loadTexts:
    ctsvAuthorizationList.setDescription("This object specifies the AAA server group which allows the TrustSec AAA library to build an AAA method list. Configuration of AAA named authorization list is only needed for the TrustSec seed device.")
_CtsvServerDeadTime_Type = Unsigned32
_CtsvServerDeadTime_Object = MibScalar
ctsvServerDeadTime = _CtsvServerDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 2),
    _CtsvServerDeadTime_Type()
)
ctsvServerDeadTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvServerDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerDeadTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsvServerDeadTime.setDescription("The object specifies how long a downloaded server should not be selected for service once it has been marked as dead.")


class _CtsvServerLoadBalanceMethod_Type(Integer32):
    """Custom type ctsvServerLoadBalanceMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("leastOutstanding", 2))
    )


_CtsvServerLoadBalanceMethod_Type.__name__ = "Integer32"
_CtsvServerLoadBalanceMethod_Object = MibScalar
ctsvServerLoadBalanceMethod = _CtsvServerLoadBalanceMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 3),
    _CtsvServerLoadBalanceMethod_Type()
)
ctsvServerLoadBalanceMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvServerLoadBalanceMethod.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerLoadBalanceMethod.setDescription("This object specifies the load-balance method used for selecting a downloaded server. none - no load-balance method used. leastOutstanding - choose the server with least outstanding transactions.")
_CtsvServerLoadBalanceBatchSize_Type = Unsigned32
_CtsvServerLoadBalanceBatchSize_Object = MibScalar
ctsvServerLoadBalanceBatchSize = _CtsvServerLoadBalanceBatchSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 4),
    _CtsvServerLoadBalanceBatchSize_Type()
)
ctsvServerLoadBalanceBatchSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvServerLoadBalanceBatchSize.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerLoadBalanceBatchSize.setDescription("This object specifies the size of the transaction batch which need to be load-balanced while choosing a downloaded server. Setting this object may not be allowed if the value of ctsvServerLoadBalanceMethod is 'none'.")
_CtsvUseSameProvisionedServer_Type = TruthValue
_CtsvUseSameProvisionedServer_Object = MibScalar
ctsvUseSameProvisionedServer = _CtsvUseSameProvisionedServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 5),
    _CtsvUseSameProvisionedServer_Type()
)
ctsvUseSameProvisionedServer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvUseSameProvisionedServer.setStatus("current")
if mibBuilder.loadTexts:
    ctsvUseSameProvisionedServer.setDescription("This object specifies whether using same provisioned PAC server throughout an session. Setting this object to 'false' means don't attempt to stay with the same PAC server throughout an authentication session. Setting this object may not be allowed if the value of ctsvServerLoadBalanceMethod is 'none'.")
_CtsvAllServerTestEnabled_Type = TruthValue
_CtsvAllServerTestEnabled_Object = MibScalar
ctsvAllServerTestEnabled = _CtsvAllServerTestEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 6),
    _CtsvAllServerTestEnabled_Type()
)
ctsvAllServerTestEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvAllServerTestEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvAllServerTestEnabled.setDescription("This object specifies whether the server-aliveness automated test is enabled for all TrustSec downloaded servers. The server-aliveness automated test generates a periodic test RADIUS request message to the downloaded server and expects to get a response back in order to mark that downloaded server as alive. ctsvAllServerTestEnabled is used by those servers which do not have per-server enable configuration. Setting ctsvAllServerTestEnabled affects all the instances of ctsvServerTestEnabled in ctsvServerTestConfigTable.")
_CtsvAllServerTestDeadTime_Type = Unsigned32
_CtsvAllServerTestDeadTime_Object = MibScalar
ctsvAllServerTestDeadTime = _CtsvAllServerTestDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 7),
    _CtsvAllServerTestDeadTime_Type()
)
ctsvAllServerTestDeadTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvAllServerTestDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsvAllServerTestDeadTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsvAllServerTestDeadTime.setDescription("This object specifies the global server dead time configuration for all TrustSec downloaded servers. The value of deadtime indicates how long a server should not be retried once it has been marked as dead by the server-aliveness automated test. ctsvAllServerTestDeadTime is used by those servers which do not have per-server deadtime configuration. Setting ctsvAllServerTestDeadTime affects all the instances of ctsvServerTestDeadTime in ctsvServerTestConfigTable.")
_CtsvAllServerTestInterval_Type = Unsigned32
_CtsvAllServerTestInterval_Object = MibScalar
ctsvAllServerTestInterval = _CtsvAllServerTestInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 8),
    _CtsvAllServerTestInterval_Type()
)
ctsvAllServerTestInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvAllServerTestInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsvAllServerTestInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ctsvAllServerTestInterval.setDescription("This object specifies the global test interval for all TrustSec downloaded servers. The value of interval indicates how frequent the test RADIUS requests will be sent. ctsvAllServerTestInterval is used by those servers which do not have per-server test interval configuration. Setting ctsvAllServerTestInterval affects all the instances of ctsvServerTestInterval in ctsvServerTestConfigTable.")
_CtsvServerKeyWrapEnabled_Type = TruthValue
_CtsvServerKeyWrapEnabled_Object = MibScalar
ctsvServerKeyWrapEnabled = _CtsvServerKeyWrapEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 1, 9),
    _CtsvServerKeyWrapEnabled_Type()
)
ctsvServerKeyWrapEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvServerKeyWrapEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerKeyWrapEnabled.setDescription("This object specifies whether the TrustSec key wrap is enabled for all TrustSec downloaded servers.")
_CtsvServerTestConfigObjects_ObjectIdentity = ObjectIdentity
ctsvServerTestConfigObjects = _CtsvServerTestConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2)
)
_CtsvServerTestConfigTable_Object = MibTable
ctsvServerTestConfigTable = _CtsvServerTestConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ctsvServerTestConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestConfigTable.setDescription("A list of AAA servers with server specific TrustSec server-aliveness automated test configuration. This table contains exceptions from the global test configuration. Entry which contains same values as what are in ctsvAllServerTestEnabled, ctsvAllServerTestDeadTime, and ctsvAllServerTestInterval may be removed by the device. It is up to the agent to accept or reject such identical configuration.")
_CtsvServerTestConfigEntry_Object = MibTableRow
ctsvServerTestConfigEntry = _CtsvServerTestConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1)
)
ctsvServerTestConfigEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestAddrType"),
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestAddr"),
)
if mibBuilder.loadTexts:
    ctsvServerTestConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestConfigEntry.setDescription("An entry containing the server-aliveness automated test configuration of a particular AAA server. An entry can be created, or deleted by using ctsvServerTestRowStatus. System may remove an entry automatically if ctsvServerTestEnabled, ctsvServerTestDeadTime, and ctsvServerTestInterval contain the same value as what are in ctsvAllServerTestEnabled, ctsvAllServerTestDeadTime, ctsvAllServerTestInterval. Each AAA server is associated with a set of automatic server-aliveness test configuration. By creating, deleting or modifying an entry in this table, users can add, delete or modify the server-aliveness configuration for a particular AAA server.")
_CtsvServerTestAddrType_Type = InetAddressType
_CtsvServerTestAddrType_Object = MibTableColumn
ctsvServerTestAddrType = _CtsvServerTestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 1),
    _CtsvServerTestAddrType_Type()
)
ctsvServerTestAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvServerTestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestAddrType.setDescription("The type of Internet address for an AAA server.")


class _CtsvServerTestAddr_Type(InetAddress):
    """Custom type ctsvServerTestAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsvServerTestAddr_Type.__name__ = "InetAddress"
_CtsvServerTestAddr_Object = MibTableColumn
ctsvServerTestAddr = _CtsvServerTestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 2),
    _CtsvServerTestAddr_Type()
)
ctsvServerTestAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvServerTestAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestAddr.setDescription("The Internet address for an AAA server. The type of this address is determined by the value of the ctsvServerTestAddrType object.")
_CtsvServerTestEnabled_Type = TruthValue
_CtsvServerTestEnabled_Object = MibTableColumn
ctsvServerTestEnabled = _CtsvServerTestEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 3),
    _CtsvServerTestEnabled_Type()
)
ctsvServerTestEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsvServerTestEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestEnabled.setDescription("This object specifies whether the server-aliveness automated test is enabled or disabled for the AAA server. The server-aliveness automated test generates a periodic test RADIUS request message to the downloaded server and expects to get a response back in order to mark that downloaded server as alive, otherwise will mark it as dead.")
_CtsvServerTestDeadTime_Type = Unsigned32
_CtsvServerTestDeadTime_Object = MibTableColumn
ctsvServerTestDeadTime = _CtsvServerTestDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 4),
    _CtsvServerTestDeadTime_Type()
)
ctsvServerTestDeadTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsvServerTestDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestDeadTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsvServerTestDeadTime.setDescription("This object specifies the server-aliveness automated test dead time for the AAA server. The value of deadtime indicates how long a server should not be retried once it has been marked as dead by the server-aliveness automated test.")
_CtsvServerTestInterval_Type = Unsigned32
_CtsvServerTestInterval_Object = MibTableColumn
ctsvServerTestInterval = _CtsvServerTestInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 5),
    _CtsvServerTestInterval_Type()
)
ctsvServerTestInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsvServerTestInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ctsvServerTestInterval.setDescription("This object specifies the server-aliveness automated test interval for the AAA server. The value of interval indicates how frequent the test RADIUS requests will be sent.")


class _CtsvServerTestStorageType_Type(StorageType):
    """Custom type ctsvServerTestStorageType based on StorageType"""
    defaultValue = 2


_CtsvServerTestStorageType_Type.__name__ = "StorageType"
_CtsvServerTestStorageType_Object = MibTableColumn
ctsvServerTestStorageType = _CtsvServerTestStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 6),
    _CtsvServerTestStorageType_Type()
)
ctsvServerTestStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsvServerTestStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestStorageType.setDescription("The storage type for this conceptual row.")
_CtsvServerTestRowStatus_Type = RowStatus
_CtsvServerTestRowStatus_Object = MibTableColumn
ctsvServerTestRowStatus = _CtsvServerTestRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 2, 1, 1, 7),
    _CtsvServerTestRowStatus_Type()
)
ctsvServerTestRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsvServerTestRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerTestRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_CtsvProvisionedServerObjects_ObjectIdentity = ObjectIdentity
ctsvProvisionedServerObjects = _CtsvProvisionedServerObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3)
)
_CtsvProvisionedServerTable_Object = MibTable
ctsvProvisionedServerTable = _CtsvProvisionedServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ctsvProvisionedServerTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTable.setDescription("A list of AAA server which has been successfully provisioned with a PAC.")
_CtsvProvisionedServerEntry_Object = MibTableRow
ctsvProvisionedServerEntry = _CtsvProvisionedServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1)
)
ctsvProvisionedServerEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerAddrType"),
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerAddr"),
)
if mibBuilder.loadTexts:
    ctsvProvisionedServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerEntry.setDescription("An entry providing the information of the PAC provisioned AAA server. An entry will be created when the AAA server has been successfully provisioned with PAC. An entry will be removed when the server no longer provisioned with PAC.")
_CtsvProvisionedServerAddrType_Type = InetAddressType
_CtsvProvisionedServerAddrType_Object = MibTableColumn
ctsvProvisionedServerAddrType = _CtsvProvisionedServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 1),
    _CtsvProvisionedServerAddrType_Type()
)
ctsvProvisionedServerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAddrType.setDescription("The type of Internet address of the provisioned server.")


class _CtsvProvisionedServerAddr_Type(InetAddress):
    """Custom type ctsvProvisionedServerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsvProvisionedServerAddr_Type.__name__ = "InetAddress"
_CtsvProvisionedServerAddr_Object = MibTableColumn
ctsvProvisionedServerAddr = _CtsvProvisionedServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 2),
    _CtsvProvisionedServerAddr_Type()
)
ctsvProvisionedServerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAddr.setDescription("The Internet address of the provisioned server. The type of this address is determined by the value of the ctsvProvisionedServerAddrType object.")
_CtsvProvisionedServerPort_Type = InetPortNumber
_CtsvProvisionedServerPort_Object = MibTableColumn
ctsvProvisionedServerPort = _CtsvProvisionedServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 3),
    _CtsvProvisionedServerPort_Type()
)
ctsvProvisionedServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerPort.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerPort.setDescription("The value indicates the UDP port number used by the provisioned server.")
_CtsvProvisionedServerAuthorityId_Type = CtsAcsAuthorityIdentity
_CtsvProvisionedServerAuthorityId_Object = MibTableColumn
ctsvProvisionedServerAuthorityId = _CtsvProvisionedServerAuthorityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 4),
    _CtsvProvisionedServerAuthorityId_Type()
)
ctsvProvisionedServerAuthorityId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAuthorityId.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerAuthorityId.setDescription("This object indicates the authority identity of the provisioned server.")


class _CtsvProvisionedServerStatus_Type(Integer32):
    """Custom type ctsvProvisionedServerStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("alive", 1),
          ("dead", 2))
    )


_CtsvProvisionedServerStatus_Type.__name__ = "Integer32"
_CtsvProvisionedServerStatus_Object = MibTableColumn
ctsvProvisionedServerStatus = _CtsvProvisionedServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 5),
    _CtsvProvisionedServerStatus_Type()
)
ctsvProvisionedServerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerStatus.setDescription("This object indicates the status of the provisioned server.")
_CtsvProvisionedServerTestEnabled_Type = TruthValue
_CtsvProvisionedServerTestEnabled_Object = MibTableColumn
ctsvProvisionedServerTestEnabled = _CtsvProvisionedServerTestEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 6),
    _CtsvProvisionedServerTestEnabled_Type()
)
ctsvProvisionedServerTestEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestEnabled.setDescription("This object indicates whether the server-aliveness automated test of the provisioned server is enabled.")
_CtsvProvisionedServerTestInterval_Type = Unsigned32
_CtsvProvisionedServerTestInterval_Object = MibTableColumn
ctsvProvisionedServerTestInterval = _CtsvProvisionedServerTestInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 7),
    _CtsvProvisionedServerTestInterval_Type()
)
ctsvProvisionedServerTestInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestInterval.setDescription("This object indicates the operational server-aliveness automated test interval of the provisioned server. The interval is used to indicate how often the test RADIUS request should be sent to the PAC server.")
_CtsvProvisionedServerTestDeadTime_Type = Unsigned32
_CtsvProvisionedServerTestDeadTime_Object = MibTableColumn
ctsvProvisionedServerTestDeadTime = _CtsvProvisionedServerTestDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 8),
    _CtsvProvisionedServerTestDeadTime_Type()
)
ctsvProvisionedServerTestDeadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestDeadTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsvProvisionedServerTestDeadTime.setDescription("This object indicates the server-aliveness automated test deadtime of the provisioned server. The deadtime indicates how long the PAC provisioned server should not be retried once it has been marked dead during the server-aliveness automated test.")
_CtsvProvisionedServerKeyWrapEnabled_Type = TruthValue
_CtsvProvisionedServerKeyWrapEnabled_Object = MibTableColumn
ctsvProvisionedServerKeyWrapEnabled = _CtsvProvisionedServerKeyWrapEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 3, 1, 1, 9),
    _CtsvProvisionedServerKeyWrapEnabled_Type()
)
ctsvProvisionedServerKeyWrapEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvProvisionedServerKeyWrapEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvProvisionedServerKeyWrapEnabled.setDescription("This object indicates the TrustSec key wrap operational status of the provisioned server.")
_CtsvDownloadServerListObjects_ObjectIdentity = ObjectIdentity
ctsvDownloadServerListObjects = _CtsvDownloadServerListObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4)
)
_CtsvDownloadServerListTable_Object = MibTable
ctsvDownloadServerListTable = _CtsvDownloadServerListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ctsvDownloadServerListTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerListTable.setDescription("A list of the downloaded server list in the TrustSec system.")
_CtsvDownloadServerListEntry_Object = MibTableRow
ctsvDownloadServerListEntry = _CtsvDownloadServerListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4, 1, 1)
)
ctsvDownloadServerListEntry.setIndexNames(
    (1, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerListName"),
)
if mibBuilder.loadTexts:
    ctsvDownloadServerListEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerListEntry.setDescription("An entry containing the information of the specific downloaded server list in TrustSec system. An entry is created when a new downloaded server list has been acquired during the TrustSec environment data downloaded. An entry will be removed if the downloaded server list is removed after TrustSec environment data refresh.")


class _CtsvDownloadServerListName_Type(SnmpAdminString):
    """Custom type ctsvDownloadServerListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CtsvDownloadServerListName_Type.__name__ = "SnmpAdminString"
_CtsvDownloadServerListName_Object = MibTableColumn
ctsvDownloadServerListName = _CtsvDownloadServerListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4, 1, 1, 1),
    _CtsvDownloadServerListName_Type()
)
ctsvDownloadServerListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvDownloadServerListName.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerListName.setDescription("This object indicates the name of the downloaded server list.")


class _CtsvDownloadServerListGenNum_Type(OctetString):
    """Custom type ctsvDownloadServerListGenNum based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CtsvDownloadServerListGenNum_Type.__name__ = "OctetString"
_CtsvDownloadServerListGenNum_Object = MibTableColumn
ctsvDownloadServerListGenNum = _CtsvDownloadServerListGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4, 1, 1, 2),
    _CtsvDownloadServerListGenNum_Type()
)
ctsvDownloadServerListGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerListGenNum.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerListGenNum.setDescription("A hexadecimal string indicating the generation number of the specific downloaded server list.")
_CtsvDownloadServerListServerCount_Type = Unsigned32
_CtsvDownloadServerListServerCount_Object = MibTableColumn
ctsvDownloadServerListServerCount = _CtsvDownloadServerListServerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 4, 1, 1, 3),
    _CtsvDownloadServerListServerCount_Type()
)
ctsvDownloadServerListServerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerListServerCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerListServerCount.setDescription("This object indicates the number of servers within the downloaded server list.")
_CtsvDownloadServerObjects_ObjectIdentity = ObjectIdentity
ctsvDownloadServerObjects = _CtsvDownloadServerObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5)
)
_CtsvDownloadServerTable_Object = MibTable
ctsvDownloadServerTable = _CtsvDownloadServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ctsvDownloadServerTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerTable.setDescription("A list of downloaded server in the TrustSec system.")
_CtsvDownloadServerEntry_Object = MibTableRow
ctsvDownloadServerEntry = _CtsvDownloadServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1)
)
ctsvDownloadServerEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerListName"),
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerAddrType"),
    (0, "CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerAddr"),
)
if mibBuilder.loadTexts:
    ctsvDownloadServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerEntry.setDescription("An entry containing the information of the specific downloaded server. An entry is created when a downloaded server is added during TrustSec environment data downloaded. An entry is removed if the downloaded server is removed after TrustSec environment data downloaded.")
_CtsvDownloadServerAddrType_Type = InetAddressType
_CtsvDownloadServerAddrType_Object = MibTableColumn
ctsvDownloadServerAddrType = _CtsvDownloadServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 1),
    _CtsvDownloadServerAddrType_Type()
)
ctsvDownloadServerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvDownloadServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerAddrType.setDescription("The type of Internet address of the downloaded server.")


class _CtsvDownloadServerAddr_Type(InetAddress):
    """Custom type ctsvDownloadServerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsvDownloadServerAddr_Type.__name__ = "InetAddress"
_CtsvDownloadServerAddr_Object = MibTableColumn
ctsvDownloadServerAddr = _CtsvDownloadServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 2),
    _CtsvDownloadServerAddr_Type()
)
ctsvDownloadServerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsvDownloadServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerAddr.setDescription("The Internet address of the downloaded server. The type of this address is determined by the value of the ctsvDownloadServerAddrType object.")
_CtsvDownloadServerPort_Type = InetPortNumber
_CtsvDownloadServerPort_Object = MibTableColumn
ctsvDownloadServerPort = _CtsvDownloadServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 3),
    _CtsvDownloadServerPort_Type()
)
ctsvDownloadServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerPort.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerPort.setDescription("This object indicates the UDP port number used by the downloaded server.")
_CtsvDownloadServerProvisioned_Type = TruthValue
_CtsvDownloadServerProvisioned_Object = MibTableColumn
ctsvDownloadServerProvisioned = _CtsvDownloadServerProvisioned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 4),
    _CtsvDownloadServerProvisioned_Type()
)
ctsvDownloadServerProvisioned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerProvisioned.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerProvisioned.setDescription("This object indicates whether the downloaded server have been successfully provisioned.")
_CtsvDownloadServerAuthorityId_Type = CtsAcsAuthorityIdentity
_CtsvDownloadServerAuthorityId_Object = MibTableColumn
ctsvDownloadServerAuthorityId = _CtsvDownloadServerAuthorityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 5),
    _CtsvDownloadServerAuthorityId_Type()
)
ctsvDownloadServerAuthorityId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerAuthorityId.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerAuthorityId.setDescription("This object indicates the Authorization Identifier of the downloaded server.")


class _CtsvDownloadServerStatus_Type(Integer32):
    """Custom type ctsvDownloadServerStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("alive", 1),
          ("dead", 2))
    )


_CtsvDownloadServerStatus_Type.__name__ = "Integer32"
_CtsvDownloadServerStatus_Object = MibTableColumn
ctsvDownloadServerStatus = _CtsvDownloadServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 6),
    _CtsvDownloadServerStatus_Type()
)
ctsvDownloadServerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerStatus.setDescription("This object indicates the status of the downloaded server.")
_CtsvDownloadServerTestEnabled_Type = TruthValue
_CtsvDownloadServerTestEnabled_Object = MibTableColumn
ctsvDownloadServerTestEnabled = _CtsvDownloadServerTestEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 7),
    _CtsvDownloadServerTestEnabled_Type()
)
ctsvDownloadServerTestEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestEnabled.setDescription("This object indicates whether the server-aliveness automated test of the downloaded server is currently enabled or disabled.")
_CtsvDownloadServerTestInterval_Type = Unsigned32
_CtsvDownloadServerTestInterval_Object = MibTableColumn
ctsvDownloadServerTestInterval = _CtsvDownloadServerTestInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 8),
    _CtsvDownloadServerTestInterval_Type()
)
ctsvDownloadServerTestInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestInterval.setDescription("This object indicates the operational test interval of the downloaded server. The interval is used to indicate how often the test RADIUS request should be sent to the downloaded server.")
_CtsvDownloadServerTestDeadTime_Type = Unsigned32
_CtsvDownloadServerTestDeadTime_Object = MibTableColumn
ctsvDownloadServerTestDeadTime = _CtsvDownloadServerTestDeadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 9),
    _CtsvDownloadServerTestDeadTime_Type()
)
ctsvDownloadServerTestDeadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestDeadTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestDeadTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsvDownloadServerTestDeadTime.setDescription("This object indicates the operational deadtime of the downloaded server.")
_CtsvDownloadServerKeyWrapEnabled_Type = TruthValue
_CtsvDownloadServerKeyWrapEnabled_Object = MibTableColumn
ctsvDownloadServerKeyWrapEnabled = _CtsvDownloadServerKeyWrapEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 5, 1, 1, 10),
    _CtsvDownloadServerKeyWrapEnabled_Type()
)
ctsvDownloadServerKeyWrapEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsvDownloadServerKeyWrapEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsvDownloadServerKeyWrapEnabled.setDescription("This object indicates the TrustSec key wrap operational status of the downloaded server. Among all the servers in the same server list, only one server can have operational key wrap enabled if the value of ctsvAllServerKeyWrapEnabled is 'true'.")
_CtsvNotificationControlObjects_ObjectIdentity = ObjectIdentity
ctsvNotificationControlObjects = _CtsvNotificationControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 6)
)
_CtsvNoRadiusServerNotifEnable_Type = TruthValue
_CtsvNoRadiusServerNotifEnable_Object = MibScalar
ctsvNoRadiusServerNotifEnable = _CtsvNoRadiusServerNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 6, 1),
    _CtsvNoRadiusServerNotifEnable_Type()
)
ctsvNoRadiusServerNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvNoRadiusServerNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvNoRadiusServerNotifEnable.setDescription("This variable specifies whether the system generates the ctsvNoRadiusServerNotif. A value of 'false' will prevent ctsvNoRadiusServerNotif notifications from being generated by this system.")
_CtsvNoProvisionSecretNotifEnable_Type = TruthValue
_CtsvNoProvisionSecretNotifEnable_Object = MibScalar
ctsvNoProvisionSecretNotifEnable = _CtsvNoProvisionSecretNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 6, 2),
    _CtsvNoProvisionSecretNotifEnable_Type()
)
ctsvNoProvisionSecretNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsvNoProvisionSecretNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsvNoProvisionSecretNotifEnable.setDescription("This variable specifies whether the system generates the ctsvNoProvisionSecretNotif. A value of 'false' will prevent ctsvNoProvisionSecretNotif notifications from being generated by this system.")
_CtsvNotificationOnlyInfoObjects_ObjectIdentity = ObjectIdentity
ctsvNotificationOnlyInfoObjects = _CtsvNotificationOnlyInfoObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 7)
)
_CtsvServerNotifMsg_Type = SnmpAdminString
_CtsvServerNotifMsg_Object = MibScalar
ctsvServerNotifMsg = _CtsvServerNotifMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 7, 1),
    _CtsvServerNotifMsg_Type()
)
ctsvServerNotifMsg.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsvServerNotifMsg.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerNotifMsg.setDescription("This object indicates detail message associated with notifications.")
_CtsvServerNoProvisionSecretAddrType_Type = InetAddressType
_CtsvServerNoProvisionSecretAddrType_Object = MibScalar
ctsvServerNoProvisionSecretAddrType = _CtsvServerNoProvisionSecretAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 7, 2),
    _CtsvServerNoProvisionSecretAddrType_Type()
)
ctsvServerNoProvisionSecretAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsvServerNoProvisionSecretAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerNoProvisionSecretAddrType.setDescription("This object indicates the type of IP address for which server has no shared secret available for provisioning PAC.")
_CtsvServerNoProvisionSecretAddr_Type = InetAddress
_CtsvServerNoProvisionSecretAddr_Object = MibScalar
ctsvServerNoProvisionSecretAddr = _CtsvServerNoProvisionSecretAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 1, 7, 3),
    _CtsvServerNoProvisionSecretAddr_Type()
)
ctsvServerNoProvisionSecretAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsvServerNoProvisionSecretAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctsvServerNoProvisionSecretAddr.setDescription("This object indicates the IP address for which server has no shared secret available for provisioning PAC. The type of this address is determined by the value of ctsvServerNoProvisionSecretAddrType object.")
_CiscoTrustSecServerMIBConform_ObjectIdentity = ObjectIdentity
ciscoTrustSecServerMIBConform = _CiscoTrustSecServerMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2)
)
_CiscoTrustSecServerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTrustSecServerMIBCompliances = _CiscoTrustSecServerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 1)
)
_CiscoTrustSecServerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTrustSecServerMIBGroups = _CiscoTrustSecServerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2)
)

# Managed Objects groups

ciscoTrustSecMIBServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 1)
)
ciscoTrustSecMIBServerConfigGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvAuthorizationList"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerDeadTime"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerLoadBalanceMethod"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerLoadBalanceBatchSize"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvUseSameProvisionedServer"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBServerConfigGroup.setDescription("A collection of objects that provides the configuration for TrustSec downloaded server group.")

ciscoTrustSecMIBGlobalServerTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 2)
)
ciscoTrustSecMIBGlobalServerTestGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvAllServerTestEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvAllServerTestDeadTime"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvAllServerTestInterval"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBGlobalServerTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBGlobalServerTestGroup.setDescription("A collection of objects that provides the global configuration of server-aliveness automated test.")

ciscoTrustSecMIBServerTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 3)
)
ciscoTrustSecMIBServerTestGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestDeadTime"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestInterval"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestStorageType"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerTestRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBServerTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBServerTestGroup.setDescription("A collection of objects that provides the per-server configuration of server-aliveness automated test.")

ciscoTrustSecMIBProvisionedServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 4)
)
ciscoTrustSecMIBProvisionedServerGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerPort"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerAuthorityId"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerStatus"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerTestEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerTestInterval"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerTestDeadTime"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBProvisionedServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBProvisionedServerGroup.setDescription("A collection of objects that provides the configuration for the individual server in the PAC server list.")

ciscoTrustSecMIBDownloadServerListGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 5)
)
ciscoTrustSecMIBDownloadServerListGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerListGenNum"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerListServerCount"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBDownloadServerListGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBDownloadServerListGroup.setDescription("A collection of objects that provides the configuration for the individual downloaded server list.")

ciscoTrustSecMIBDownloadServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 6)
)
ciscoTrustSecMIBDownloadServerGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerPort"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerProvisioned"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerAuthorityId"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerStatus"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerTestEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerTestInterval"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerTestDeadTime"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecMIBDownloadServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecMIBDownloadServerGroup.setDescription("A collection of objects that provides the configuration for the individual server in the downloaded server group.")

ciscoTrustSecServerMIBKeyWrapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 7)
)
ciscoTrustSecServerMIBKeyWrapGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerKeyWrapEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvProvisionedServerKeyWrapEnabled"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvDownloadServerKeyWrapEnabled"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBKeyWrapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBKeyWrapGroup.setDescription("A collection of objects that provides the Trustsec key wrap information for the downloaded servers.")

ciscoTrustSecServerMIBNotifsCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 8)
)
ciscoTrustSecServerMIBNotifsCtrlGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvNoRadiusServerNotifEnable"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvNoProvisionSecretNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsCtrlGroup.setDescription("A collection of objects providing notification control for TrustSec Server.")

ciscoTrustSecServerMIBNotifsOnlyInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 9)
)
ciscoTrustSecServerMIBNotifsOnlyInfoGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNotifMsg"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNoProvisionSecretAddrType"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNoProvisionSecretAddr"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsOnlyInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsOnlyInfoGroup.setDescription("A collection of objects providing the notification information for TrustSec Server.")


# Notification objects

ctsvNoRadiusServerNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 0, 1)
)
ctsvNoRadiusServerNotif.setObjects(
    ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNotifMsg")
)
if mibBuilder.loadTexts:
    ctsvNoRadiusServerNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsvNoRadiusServerNotif.setDescription("A ctsvNoRadiusServerNotif is generated if there is no RADIUS servers available for a CTS AAA request.")

ctsvNoProvisionSecretNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 0, 2)
)
ctsvNoProvisionSecretNotif.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNoProvisionSecretAddrType"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvServerNoProvisionSecretAddr"))
)
if mibBuilder.loadTexts:
    ctsvNoProvisionSecretNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsvNoProvisionSecretNotif.setDescription("A ctsvNoProvisionSecretNotif is generated if the system does not have share secret available in order to provision a RADIUS server with PAC.")


# Notifications groups

ciscoTrustSecServerMIBNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 2, 10)
)
ciscoTrustSecServerMIBNotifsGroup.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ctsvNoRadiusServerNotif"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ctsvNoProvisionSecretNotif"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBNotifsGroup.setDescription("A collection of notifications for TrustSec server.")


# Agent capabilities


# Module compliance

ciscoTrustSecServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 1, 1)
)
ciscoTrustSecServerMIBCompliance.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBServerConfigGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBGlobalServerTestGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBServerTestGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBProvisionedServerGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBDownloadServerListGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBDownloadServerGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBCompliance.setDescription("The compliance statement for the CISCO-TRUSTSEC-SERVER-MIB.")

ciscoTrustSecServerMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 741, 2, 1, 2)
)
ciscoTrustSecServerMIBCompliance2.setObjects(
      *(("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBServerConfigGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBGlobalServerTestGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBServerTestGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBProvisionedServerGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBDownloadServerListGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecMIBDownloadServerGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecServerMIBKeyWrapGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecServerMIBNotifsCtrlGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecServerMIBNotifsOnlyInfoGroup"),
        ("CISCO-TRUSTSEC-SERVER-MIB", "ciscoTrustSecServerMIBNotifsGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecServerMIBCompliance2.setDescription("The compliance statement for the CISCO-TRUSTSEC-SERVER-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-SERVER-MIB",
    **{"ciscoTrustSecServerMIB": ciscoTrustSecServerMIB,
       "ciscoTrustSecServerMIBNotifs": ciscoTrustSecServerMIBNotifs,
       "ctsvNoRadiusServerNotif": ctsvNoRadiusServerNotif,
       "ctsvNoProvisionSecretNotif": ctsvNoProvisionSecretNotif,
       "ciscoTrustSecServerMIBObjects": ciscoTrustSecServerMIBObjects,
       "ctsvGlobalServerConfigObjects": ctsvGlobalServerConfigObjects,
       "ctsvAuthorizationList": ctsvAuthorizationList,
       "ctsvServerDeadTime": ctsvServerDeadTime,
       "ctsvServerLoadBalanceMethod": ctsvServerLoadBalanceMethod,
       "ctsvServerLoadBalanceBatchSize": ctsvServerLoadBalanceBatchSize,
       "ctsvUseSameProvisionedServer": ctsvUseSameProvisionedServer,
       "ctsvAllServerTestEnabled": ctsvAllServerTestEnabled,
       "ctsvAllServerTestDeadTime": ctsvAllServerTestDeadTime,
       "ctsvAllServerTestInterval": ctsvAllServerTestInterval,
       "ctsvServerKeyWrapEnabled": ctsvServerKeyWrapEnabled,
       "ctsvServerTestConfigObjects": ctsvServerTestConfigObjects,
       "ctsvServerTestConfigTable": ctsvServerTestConfigTable,
       "ctsvServerTestConfigEntry": ctsvServerTestConfigEntry,
       "ctsvServerTestAddrType": ctsvServerTestAddrType,
       "ctsvServerTestAddr": ctsvServerTestAddr,
       "ctsvServerTestEnabled": ctsvServerTestEnabled,
       "ctsvServerTestDeadTime": ctsvServerTestDeadTime,
       "ctsvServerTestInterval": ctsvServerTestInterval,
       "ctsvServerTestStorageType": ctsvServerTestStorageType,
       "ctsvServerTestRowStatus": ctsvServerTestRowStatus,
       "ctsvProvisionedServerObjects": ctsvProvisionedServerObjects,
       "ctsvProvisionedServerTable": ctsvProvisionedServerTable,
       "ctsvProvisionedServerEntry": ctsvProvisionedServerEntry,
       "ctsvProvisionedServerAddrType": ctsvProvisionedServerAddrType,
       "ctsvProvisionedServerAddr": ctsvProvisionedServerAddr,
       "ctsvProvisionedServerPort": ctsvProvisionedServerPort,
       "ctsvProvisionedServerAuthorityId": ctsvProvisionedServerAuthorityId,
       "ctsvProvisionedServerStatus": ctsvProvisionedServerStatus,
       "ctsvProvisionedServerTestEnabled": ctsvProvisionedServerTestEnabled,
       "ctsvProvisionedServerTestInterval": ctsvProvisionedServerTestInterval,
       "ctsvProvisionedServerTestDeadTime": ctsvProvisionedServerTestDeadTime,
       "ctsvProvisionedServerKeyWrapEnabled": ctsvProvisionedServerKeyWrapEnabled,
       "ctsvDownloadServerListObjects": ctsvDownloadServerListObjects,
       "ctsvDownloadServerListTable": ctsvDownloadServerListTable,
       "ctsvDownloadServerListEntry": ctsvDownloadServerListEntry,
       "ctsvDownloadServerListName": ctsvDownloadServerListName,
       "ctsvDownloadServerListGenNum": ctsvDownloadServerListGenNum,
       "ctsvDownloadServerListServerCount": ctsvDownloadServerListServerCount,
       "ctsvDownloadServerObjects": ctsvDownloadServerObjects,
       "ctsvDownloadServerTable": ctsvDownloadServerTable,
       "ctsvDownloadServerEntry": ctsvDownloadServerEntry,
       "ctsvDownloadServerAddrType": ctsvDownloadServerAddrType,
       "ctsvDownloadServerAddr": ctsvDownloadServerAddr,
       "ctsvDownloadServerPort": ctsvDownloadServerPort,
       "ctsvDownloadServerProvisioned": ctsvDownloadServerProvisioned,
       "ctsvDownloadServerAuthorityId": ctsvDownloadServerAuthorityId,
       "ctsvDownloadServerStatus": ctsvDownloadServerStatus,
       "ctsvDownloadServerTestEnabled": ctsvDownloadServerTestEnabled,
       "ctsvDownloadServerTestInterval": ctsvDownloadServerTestInterval,
       "ctsvDownloadServerTestDeadTime": ctsvDownloadServerTestDeadTime,
       "ctsvDownloadServerKeyWrapEnabled": ctsvDownloadServerKeyWrapEnabled,
       "ctsvNotificationControlObjects": ctsvNotificationControlObjects,
       "ctsvNoRadiusServerNotifEnable": ctsvNoRadiusServerNotifEnable,
       "ctsvNoProvisionSecretNotifEnable": ctsvNoProvisionSecretNotifEnable,
       "ctsvNotificationOnlyInfoObjects": ctsvNotificationOnlyInfoObjects,
       "ctsvServerNotifMsg": ctsvServerNotifMsg,
       "ctsvServerNoProvisionSecretAddrType": ctsvServerNoProvisionSecretAddrType,
       "ctsvServerNoProvisionSecretAddr": ctsvServerNoProvisionSecretAddr,
       "ciscoTrustSecServerMIBConform": ciscoTrustSecServerMIBConform,
       "ciscoTrustSecServerMIBCompliances": ciscoTrustSecServerMIBCompliances,
       "ciscoTrustSecServerMIBCompliance": ciscoTrustSecServerMIBCompliance,
       "ciscoTrustSecServerMIBCompliance2": ciscoTrustSecServerMIBCompliance2,
       "ciscoTrustSecServerMIBGroups": ciscoTrustSecServerMIBGroups,
       "ciscoTrustSecMIBServerConfigGroup": ciscoTrustSecMIBServerConfigGroup,
       "ciscoTrustSecMIBGlobalServerTestGroup": ciscoTrustSecMIBGlobalServerTestGroup,
       "ciscoTrustSecMIBServerTestGroup": ciscoTrustSecMIBServerTestGroup,
       "ciscoTrustSecMIBProvisionedServerGroup": ciscoTrustSecMIBProvisionedServerGroup,
       "ciscoTrustSecMIBDownloadServerListGroup": ciscoTrustSecMIBDownloadServerListGroup,
       "ciscoTrustSecMIBDownloadServerGroup": ciscoTrustSecMIBDownloadServerGroup,
       "ciscoTrustSecServerMIBKeyWrapGroup": ciscoTrustSecServerMIBKeyWrapGroup,
       "ciscoTrustSecServerMIBNotifsCtrlGroup": ciscoTrustSecServerMIBNotifsCtrlGroup,
       "ciscoTrustSecServerMIBNotifsOnlyInfoGroup": ciscoTrustSecServerMIBNotifsOnlyInfoGroup,
       "ciscoTrustSecServerMIBNotifsGroup": ciscoTrustSecServerMIBNotifsGroup}
)
